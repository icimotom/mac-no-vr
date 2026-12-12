#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VR Yudi · programa do Mac (versão 3.3)

Faz duas coisas:
  1. Entrega as páginas (mac.html etc.) em http://localhost:8000
  2. Recebe os comandos que a página mac.html repassa do celular
     e executa no Mac: mover o mouse, clicar, rolar, digitar, volume.

Não precisa instalar nada: usa só o Python que já vem no Mac.

Segurança:
  - Só aceita conexões do próprio Mac (127.0.0.1). O celular nunca fala
    direto com este programa; ele fala com a página mac.html.
  - Cada comando precisa de uma senha (token) sorteada a cada execução,
    que só a página aberta em localhost consegue ler.
  - Para parar tudo: Ctrl + C nesta janela, ou feche a janela.

Uso:  python3 servidor.py            (abre o Chrome sozinho)
      python3 servidor.py --sem-navegador
"""
import ctypes
import json
import os
import platform
import secrets
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

VERSAO = "3.3"
PASTA = os.path.dirname(os.path.abspath(__file__))
TOKEN = secrets.token_urlsafe(24)
PORTAS = range(8000, 8010)
MAX_CORPO = 16 * 1024          # tamanho máximo de um pedido
MAX_COMANDOS = 64              # comandos por pedido

CMD, SHIFT = 1 << 20, 1 << 17  # modificadores do macOS
# nome → (código da tecla no macOS, modificadores)
TECLAS = {
    "enter": (36, 0), "apagar": (51, 0), "espaco": (49, 0), "tab": (48, 0), "esc": (53, 0),
    "esquerda": (123, 0), "direita": (124, 0), "baixo": (125, 0), "cima": (126, 0),
    "voltar": (33, CMD),        # Cmd + [  → voltar no navegador
    "avancar": (30, CMD),       # Cmd + ]
    "telacheia": (3, 0),        # tecla F  → tela cheia no YouTube
}


# --------------------------------------------------------------------------
# Controle real (macOS, via CoreGraphics; sem bibliotecas extras)
# --------------------------------------------------------------------------
class CGPoint(ctypes.Structure):
    _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double)]


class CGSize(ctypes.Structure):
    _fields_ = [("width", ctypes.c_double), ("height", ctypes.c_double)]


class CGRect(ctypes.Structure):
    _fields_ = [("origin", CGPoint), ("size", CGSize)]


class ControleMac:
    nome = "macOS"

    def __init__(self):
        self.trava = threading.Lock()
        self.cg = ctypes.CDLL("/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices")
        self.cf = ctypes.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
        cg, V = self.cg, ctypes.c_void_p
        cg.CGEventCreateMouseEvent.restype = V
        cg.CGEventCreateMouseEvent.argtypes = [V, ctypes.c_uint32, CGPoint, ctypes.c_uint32]
        cg.CGEventCreateKeyboardEvent.restype = V
        cg.CGEventCreateKeyboardEvent.argtypes = [V, ctypes.c_uint16, ctypes.c_bool]
        cg.CGEventCreateScrollWheelEvent2.restype = V
        cg.CGEventCreateScrollWheelEvent2.argtypes = [V, ctypes.c_uint32, ctypes.c_uint32,
                                                      ctypes.c_int32, ctypes.c_int32, ctypes.c_int32]
        cg.CGEventKeyboardSetUnicodeString.restype = None
        cg.CGEventKeyboardSetUnicodeString.argtypes = [V, ctypes.c_ulong, ctypes.POINTER(ctypes.c_uint16)]
        cg.CGEventSetFlags.restype = None
        cg.CGEventSetFlags.argtypes = [V, ctypes.c_uint64]
        cg.CGEventSetIntegerValueField.restype = None
        cg.CGEventSetIntegerValueField.argtypes = [V, ctypes.c_uint32, ctypes.c_int64]
        cg.CGEventPost.restype = None
        cg.CGEventPost.argtypes = [ctypes.c_uint32, V]
        cg.CGMainDisplayID.restype = ctypes.c_uint32
        cg.CGMainDisplayID.argtypes = []
        cg.CGDisplayBounds.restype = CGRect
        cg.CGDisplayBounds.argtypes = [ctypes.c_uint32]
        cg.AXIsProcessTrusted.restype = ctypes.c_bool
        cg.AXIsProcessTrusted.argtypes = []
        self.cf.CFRelease.restype = None
        self.cf.CFRelease.argtypes = [V]

    # ---- permissões e tela ----
    def acessibilidade(self):
        return bool(self.cg.AXIsProcessTrusted())

    def pedir_acessibilidade(self):
        """Mostra o aviso do macOS pedindo a permissão de Acessibilidade."""
        try:
            cg, cf, V = self.cg, self.cf, ctypes.c_void_p
            chave = V.in_dll(cg, "kAXTrustedCheckOptionPrompt")
            sim = V.in_dll(cf, "kCFBooleanTrue")
            cf.CFDictionaryCreate.restype = V
            cf.CFDictionaryCreate.argtypes = [V, ctypes.POINTER(V), ctypes.POINTER(V), ctypes.c_long, V, V]
            d = cf.CFDictionaryCreate(
                None, (V * 1)(chave), (V * 1)(sim), 1,
                ctypes.addressof(ctypes.c_char.in_dll(cf, "kCFTypeDictionaryKeyCallBacks")),
                ctypes.addressof(ctypes.c_char.in_dll(cf, "kCFTypeDictionaryValueCallBacks")))
            cg.AXIsProcessTrustedWithOptions.restype = ctypes.c_bool
            cg.AXIsProcessTrustedWithOptions.argtypes = [V]
            cg.AXIsProcessTrustedWithOptions(d)
            cf.CFRelease(d)
        except Exception:
            subprocess.run(["open", "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"],
                           check=False)

    def tamanho(self):
        r = self.cg.CGDisplayBounds(self.cg.CGMainDisplayID())
        return r.size.width, r.size.height

    # ---- mouse ----
    def _ponto(self, nx, ny):
        w, h = self.tamanho()
        return CGPoint(min(max(nx, 0.0), 1.0) * (w - 1), min(max(ny, 0.0), 1.0) * (h - 1))

    def _mouse(self, tipo, ponto, cliques=0):
        ev = self.cg.CGEventCreateMouseEvent(None, tipo, ponto, 0)
        if not ev:
            return
        if cliques:
            self.cg.CGEventSetIntegerValueField(ev, 1, cliques)   # 1 = número de cliques
        self.cg.CGEventPost(0, ev)
        self.cf.CFRelease(ev)

    def mover(self, nx, ny):
        with self.trava:
            self._mouse(5, self._ponto(nx, ny))                   # 5 = mouse moveu

    def clicar(self, nx, ny):
        with self.trava:
            p = self._ponto(nx, ny)
            self._mouse(5, p)
            time.sleep(0.03)
            self._mouse(1, p, 1)                                  # 1 = botão esquerdo desceu
            time.sleep(0.03)
            self._mouse(2, p, 1)                                  # 2 = botão esquerdo subiu

    def rolar(self, px):
        with self.trava:
            ev = self.cg.CGEventCreateScrollWheelEvent2(None, 0, 1, int(px), 0, 0)        # em pixels
            if ev:
                self.cg.CGEventPost(0, ev)
                self.cf.CFRelease(ev)

    # ---- teclado ----
    def _tecla(self, codigo, flags, texto=None):
        for descendo in (True, False):
            ev = self.cg.CGEventCreateKeyboardEvent(None, codigo, descendo)
            if not ev:
                return
            self.cg.CGEventSetFlags(ev, flags)
            if texto is not None:
                self.cg.CGEventKeyboardSetUnicodeString(ev, len(texto), texto)
            self.cg.CGEventPost(0, ev)
            self.cf.CFRelease(ev)
            time.sleep(0.008)

    def tecla(self, nome):
        codigo, flags = TECLAS[nome]
        with self.trava:
            self._tecla(codigo, flags)

    def texto(self, s):
        with self.trava:
            for ch in s:
                b = ch.encode("utf-16-le")
                unidades = [b[i] | (b[i + 1] << 8) for i in range(0, len(b), 2)]
                self._tecla(0, 0, (ctypes.c_uint16 * len(unidades))(*unidades))

    # ---- volume ----
    def volume(self, d):
        try:
            atual = subprocess.run(["osascript", "-e", "output volume of (get volume settings)"],
                                   capture_output=True, text=True, timeout=3).stdout.strip()
            novo = max(0, min(100, int(atual) + int(d) * 8))
            subprocess.run(["osascript", "-e", "set volume output volume %d" % novo], timeout=3, check=False)
        except Exception:
            pass


class ControleSimulado:
    """Fora do macOS: só escreve o que faria (serve para testar)."""
    nome = "simulado"

    def acessibilidade(self): return True
    def pedir_acessibilidade(self): pass
    def tamanho(self): return 1440.0, 900.0
    def mover(self, x, y): print("  [simulado] mover %.3f %.3f" % (x, y), flush=True)
    def clicar(self, x, y): print("  [simulado] clicar %.3f %.3f" % (x, y), flush=True)
    def rolar(self, px): print("  [simulado] rolar %d px" % px, flush=True)
    def tecla(self, nome): print("  [simulado] tecla %s" % nome, flush=True)
    def texto(self, s): print("  [simulado] texto %r" % s, flush=True)
    def volume(self, d): print("  [simulado] volume %d" % d, flush=True)


def criar_controle():
    if platform.system() == "Darwin":
        try:
            return ControleMac()
        except Exception as e:                       # noqa: BLE001
            print("Não consegui ligar o controle do Mac:", e)
    return ControleSimulado()


CONTROLE = criar_controle()


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf")


def executar(cmd):
    """Valida e executa um comando. Devolve True se executou."""
    if not isinstance(cmd, dict):
        return False
    a = cmd.get("a")
    if a in ("m", "clique"):
        x, y = cmd.get("x"), cmd.get("y")
        if not (_num(x) and _num(y)):
            return False
        (CONTROLE.mover if a == "m" else CONTROLE.clicar)(float(x), float(y))
    elif a == "rolar" and "px" in cmd:              # rolagem suave (mouse pela mão)
        px = cmd.get("px")
        if not _num(px) or px == 0:
            return False
        CONTROLE.rolar(int(max(-1500, min(1500, px))))
    elif a in ("rolar", "vol"):
        d = cmd.get("d")
        if not _num(d) or d == 0:
            return False
        d = 1 if d > 0 else -1
        if a == "rolar":
            CONTROLE.rolar(d * 240)
        else:
            threading.Thread(target=CONTROLE.volume, args=(d,), daemon=True).start()
    elif a == "tecla":
        k = cmd.get("k")
        if not isinstance(k, str) or k not in TECLAS:
            return False
        CONTROLE.tecla(k)
    elif a == "texto":
        s = cmd.get("s")
        if not isinstance(s, str) or not (0 < len(s) <= 8) or any(ord(c) < 32 for c in s):
            return False
        CONTROLE.texto(s)
    else:
        return False
    return True


# --------------------------------------------------------------------------
# Servidor
# --------------------------------------------------------------------------
class Pedido(SimpleHTTPRequestHandler):
    porta = 8000
    protocol_version = "HTTP/1.1"

    def __init__(self, *a, **k):
        super().__init__(*a, directory=PASTA, **k)

    def log_message(self, *a):          # silencioso
        pass

    def end_headers(self):              # nunca guardar versão velha das páginas
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    # Só o próprio Mac, e só páginas servidas por este programa
    def _origens(self):
        return ("http://localhost:%d" % self.porta, "http://127.0.0.1:%d" % self.porta)

    def _local(self):
        return self.headers.get("Host", "") in ("localhost:%d" % self.porta, "127.0.0.1:%d" % self.porta)

    def _mesma_origem(self):
        origem = self.headers.get("Origin")
        if origem is not None and origem not in self._origens():
            return False
        return self.headers.get("Sec-Fetch-Site", "same-origin") in ("same-origin", "none")

    def _json(self, codigo, obj):
        corpo = json.dumps(obj).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if not self._local():
            return self._json(403, {"erro": "somente local"})
        if self.path.split("?")[0] == "/api/info":
            if not self._mesma_origem():
                return self._json(403, {"erro": "origem"})
            w, h = CONTROLE.tamanho()
            return self._json(200, {"ok": True, "versao": VERSAO, "token": TOKEN, "modo": CONTROLE.nome,
                                    "acessibilidade": CONTROLE.acessibilidade(), "tela": {"w": w, "h": h}})
        return super().do_GET()

    def do_HEAD(self):
        if not self._local():
            return self._json(403, {"erro": "somente local"})
        return super().do_HEAD()

    def do_POST(self):
        if not self._local() or not self._mesma_origem():
            return self._json(403, {"erro": "origem"})
        if self.path != "/api/controle":
            return self._json(404, {"erro": "nao existe"})
        if not secrets.compare_digest(self.headers.get("X-VR-Token", ""), TOKEN):
            return self._json(401, {"erro": "token"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            n = -1
        if not 0 < n <= MAX_CORPO:
            return self._json(413, {"erro": "tamanho"})
        try:
            cmds = json.loads(self.rfile.read(n).decode("utf-8")).get("cmds")
        except Exception:                             # noqa: BLE001
            return self._json(400, {"erro": "json"})
        if not isinstance(cmds, list) or len(cmds) > MAX_COMANDOS:
            return self._json(400, {"erro": "cmds"})
        if not CONTROLE.acessibilidade():
            return self._json(409, {"erro": "acessibilidade"})
        feitos = 0
        for c in cmds:
            try:
                feitos += 1 if executar(c) else 0
            except Exception as e:                    # noqa: BLE001
                print("Erro ao executar comando:", e, flush=True)
        return self._json(200, {"ok": True, "feitos": feitos})


class Servidor(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):   # navegador fechou a conexão: nada a fazer
        pass


def abrir_servidor():
    for porta in PORTAS:
        try:
            Pedido.porta = porta
            return Servidor(("127.0.0.1", porta), Pedido), porta
        except OSError:
            continue
    return None, None


def main():
    servidor, porta = abrir_servidor()
    if not servidor:
        print("Não achei uma porta livre entre 8000 e 8009. Feche outras janelas do Terminal e tente de novo.")
        sys.exit(1)
    url = "http://localhost:%d/mac.html" % porta
    print("=" * 62)
    print("  VR Yudi · programa do Mac · versão " + VERSAO)
    print("=" * 62)
    print("  Página do Mac:  " + url)
    if porta != 8000:
        print("  (a porta 8000 estava ocupada por outra janela; usando %d)" % porta)
    print("  Controle:       " + CONTROLE.nome)
    if CONTROLE.acessibilidade():
        print("  Acessibilidade: liberada ✔")
    else:
        print("  Acessibilidade: FALTA LIBERAR")
        print("    Ajustes do Sistema › Privacidade e Segurança › Acessibilidade")
        print("    → ligue a chave do Terminal. A página avisa quando estiver ok.")
        CONTROLE.pedir_acessibilidade()
    print("  Para parar: Ctrl + C (ou feche esta janela)")
    print("=" * 62, flush=True)

    if "--sem-navegador" not in sys.argv:
        aberto = False
        if platform.system() == "Darwin":
            aberto = subprocess.run(["open", "-a", "Google Chrome", url], check=False,
                                    stderr=subprocess.DEVNULL).returncode == 0
        if not aberto:
            webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrado.")


if __name__ == "__main__":
    main()
