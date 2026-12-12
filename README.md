# VR Yudi · Mac no VR (versão 3.4)

**Celular:** https://icimotom.github.io/mac-no-vr/celular.html · **Pasta no Mac:** Documentos › VR-Yudi › conexao-mac-celular · **Repositório:** https://github.com/icimotom/mac-no-vr

> Este projeto é separado do projeto dos jogos (repositório `vr-yudi`, pasta Documentos › VR Yudi, sem hífen). Não misturar os dois.

Com o iPhone no óculos VR você:

1. **Vê o seu corpo** como um avatar (a câmera do Mac reconhece 33 pontos do corpo).
2. **Vê a tela do Mac** gigante, como um cinema.
3. **Controla o Mac**: mouse pelo olhar ou **pela mão**, clique, rolagem, teclado virtual, ditado, volume.

O Mac cuida do corpo e da tela. O celular cuida da cabeça (giroscópio) e mostra tudo em tela dividida.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `Iniciar-VR-Yudi.command` | Dois cliques para ligar tudo no Mac |
| `servidor.py` | Programa do Mac: entrega as páginas e executa mouse e teclado |
| `mac.html` | Página do Mac: câmera, código, tela, autorização e controle |
| `celular.html` | Página do iPhone: cena VR, botões pelo olhar, teclado |
| `index.html` | Página de entrada da pasta no site |

## Configuração (uma vez só)

1. **Celular:** a página fica no GitHub Pages, que é https (o iPhone exige https para liberar o giroscópio). Não precisa mais do tiiny.host. Para publicar ou atualizar, veja "Como publicar no GitHub" mais abaixo.
2. **Mac:** dê dois cliques em `Iniciar-VR-Yudi.command`.
   - Se o macOS bloquear por ser um arquivo novo: clique com o botão direito › **Abrir**.
   - Alternativa pelo Terminal: `cd ~/Documents/VR-Yudi/conexao-mac-celular && python3 servidor.py`
3. **Permissão de Acessibilidade** (para mover o mouse e digitar): o macOS mostra um aviso na primeira vez. Vá em **Ajustes do Sistema › Privacidade e Segurança › Acessibilidade** e ligue a chave do **Terminal**. A página do Mac avisa quando estiver liberado.
4. **Autorizar o celular:** na primeira conexão aparece um cartão amarelo no Mac, "Novo aparelho pedindo acesso". Clique em **Autorizar**. O Mac lembra do aparelho nas próximas vezes.

## Uso (toda vez)

**No Mac**
1. Dois cliques em `Iniciar-VR-Yudi.command`. O Chrome abre a página sozinho.
2. Passo 1: **Ligar câmera**.
3. Passo 2: **Mostrar a tela do Mac no VR** e escolha **Tela inteira**.
4. Passo 3: **Permitir controle do Mac** (fica lembrado).
   - Passo 4 (opcional, uma vez): **Liberar microfone para ditado**.

**No iPhone**
1. Aponte a câmera para o **QR code** da página do Mac e toque no link. Ele já vem com o código e conecta sozinho. (Sem QR: abra https://icimotom.github.io/mac-no-vr/, toque em "Abrir no celular", digite o código de 4 números e toque em **Conectar**.)
2. Toque em **Entrar no VR** e permita o movimento. Coloque no óculos.

Os dois precisam estar na mesma Wi-Fi. No topo das duas páginas aparece a versão (v3.4). Se forem diferentes, o VR avisa: envie o `celular.html` novo para o GitHub e recarregue o Mac.

## Dentro do VR

A bolinha branca no centro da visão é a sua mira. Para apertar qualquer botão, mire nele e segure cerca de 1 segundo, até o círculo verde encher.

Olhe um pouco para baixo para ver a barra:

| Botão | O que faz |
|---|---|
| 🖱 Mouse | Liga ou desliga o mouse pelo olhar. Ligado, o cursor do Mac segue a sua mira na tela |
| ✋ Mão | Liga o **mouse pela mão** (a câmera do Mac vê a sua mão). Desliga o mouse pelo olhar |
| 👁 Auto-clique | Ligado: parar o olhar 1 s num ponto da tela dá um clique. Desligue para assistir sem clicar sem querer |
| ⌨️ Teclado | Abre o teclado virtual abaixo da tela, no lugar da barra (cada tecla leva 0,5 s de olhar). **✕ fechar** traz a barra de volta |
| 🎤 ditar (no teclado) | Liga o ditado: o que você falar perto do Mac é digitado. Olhe de novo para desligar |
| ⬆️ ⬇️ | Rola a página (continuar olhando repete) |
| ⬅️ Voltar | Volta uma página no navegador |
| ⏯ Play/Pausa | Tecla espaço (YouTube, Netflix etc.) |
| 🔉 🔊 | Volume do Mac |
| ➖ ➕ | Tamanho da tela |
| 🎬 Cinema | Sala escura |
| 🧍 Boneco | Mostra ou esconde o seu avatar |
| 🎯 Centralizar | Traz tudo de volta para a sua frente |

**Três jeitos de clicar** (com o Mouse ligado):
- parar o olhar 1 s (Auto-clique);
- toque rápido na tela do celular ou o botão do óculos;
- erguer o **braço direito** acima da cabeça (a câmera do Mac vê).

O anel verde na tela mostra na hora onde o clique vai cair. O cursor de verdade aparece logo depois, com o pequeno atraso do vídeo.

**Toque longo** na tela do celular volta ao painel. Com o Mouse desligado, o toque rápido recentraliza.

### Mouse pela mão

Fique de frente para a câmera do Mac, com a mão aparecendo na imagem. Funciona como um trackpad no ar:

| Gesto | O que faz |
|---|---|
| ✋ Mão aberta se movendo | Move o cursor. Movimento rápido anda mais, devagar dá precisão |
| 👌 Juntar polegar e indicador e soltar (outros dedos abertos) | Clique |
| 👌 Juntar, **segurar** e mover a mão para cima ou para baixo | Rola a página, como arrastar a barra lateral |
| ✊ Mão fechada | Pausa: reposicione a mão sem mexer o cursor |

No VR, o anel na tela mostra onde está o cursor: **verde** movendo, **amarelo** com a pinça fechada, **azul** rolando, **apagado** quando a câmera não vê a mão. Na imagem da câmera do Mac a mão aparece desenhada.

Liga pelo botão ✋ no VR ou pelo passo 5 da página do Mac (bom para treinar sem o óculos). Precisa da câmera ligada (passo 1) e do controle permitido (passo 3).

Ajustes finos ficam no começo da seção "Mouse pela mão" do `mac.html`: `GANHO_MAO` (velocidade), `PINCA_ENTRA`/`PINCA_SAI` (sensibilidade do clique), `ROLAR_GANHO`.

### Exemplo: abrir um vídeo no YouTube
1. Ligue 🖱 Mouse. Olhe para a barra de busca do YouTube e segure 1 s (clique).
2. Abra ⌨️ Teclado. Olhe para **🎤 ditar** e fale o nome do vídeo (ou "digite" olhando as letras). Termine em ⏎.
3. Feche o teclado, olhe para o vídeo e segure 1 s.
4. Desligue 👁 Auto-clique (ou 🖱 Mouse) para assistir. Use 🎬 e ➕ para o modo cinema.

## Como publicar no GitHub

O repositório `mac-no-vr` guarda só os arquivos desta pasta, direto na raiz.

**Criar (uma vez)**
1. Em https://github.com/new, nome `mac-no-vr`, **Public**, **Create repository**.
2. Clique em "uploading an existing file" e arraste os 6 arquivos desta pasta. **Commit changes**.
3. **Settings › Pages**: em Branch escolha `main` e pasta `/ (root)`, **Save**. Em 1 a 2 minutos o site fica em https://icimotom.github.io/mac-no-vr/

**Atualizar (quando um arquivo mudar)**
1. No repositório: **Add file › Upload files**, arraste os arquivos que mudaram e **Commit changes**.

Se o repositório tiver outro nome, troque o endereço em "Trocar o endereço da página do celular", na página do Mac.

O `servidor.py` vai junto só como cópia de segurança: ele roda no Mac, não no site.

## Segurança

- **Só aparelhos autorizados** recebem o corpo, a tela e podem controlar. Quem só adivinhar o código de 4 números não vê nem controla nada. "Esquecer todos" na página do Mac apaga as autorizações.
- O controle só funciona com o botão **Permitir controle** ligado e a tela inteira sendo mostrada.
- O `servidor.py` só aceita conexões do próprio Mac (127.0.0.1), confere a origem do pedido e exige uma senha sorteada a cada execução. Aceita apenas uma lista fixa de comandos (mover, clicar, rolar, teclas conhecidas, texto curto, volume).
- Para cortar tudo na hora: feche a janela do Terminal, ou clique em "Controle permitido" para bloquear.

## Como funciona

```
 iPhone (celular.html)            Mac (mac.html no Chrome)          Mac (servidor.py)
 cabeça → mira → comandos  ──▶   confere autorização       ──▶   mouse / teclado / volume
 cena 3D em tela dividida  ◀──   corpo (MediaPipe Pose)            (CoreGraphics, sem instalar nada)
                           ◀──   vídeo da tela (WebRTC)
        └────────── WebRTC direto pela Wi-Fi (PeerJS só apresenta os dois) ──────────┘
```

### Mensagens (JSON pelo canal de dados)

| `t` | Direção | Campos | Significado |
|---|---|---|---|
| `oi` | ambos | `de`, `v`, `id` (só celular) | Apresentação, versão e identificação do aparelho |
| `auth` | Mac → celular | `ok` | Aparelho autorizado ou aguardando |
| `estado` | Mac → celular | `tela`, `controle`, `motivo` | Se dá para controlar e, se não, o que falta |
| `pose` | Mac → celular | `p` (33×[x,y,z,visibilidade]), `g` | Esqueleto em metros e gesto atual |
| `gesto` / `sem_corpo` | Mac → celular | `g` | Mudança de gesto / ninguém na câmera |
| `batida` | Mac → celular | — | "Estou vivo", 4x por segundo |
| `tela_parou` | Mac → celular | — | O Mac parou de mostrar a tela |
| `ping` / `pong` | celular ↔ Mac | `ts` | Latência |
| `ditado` | Mac → celular | `on`, `txt`, `erro` | Ditado ligado/desligado e o trecho que está sendo ouvido |
| `mao` | Mac → celular | `on`, `x`, `y`, `v`, `p`, `r`, `erro` | Mouse pela mão: posição do cursor, mão visível, pinça, rolando |
| `mao_clique` | Mac → celular | — | A mão clicou (o VR toca um bip) |
| `c` | celular → Mac | `a` + dados | Comando de controle (abaixo) |

Comandos (`a`): `m` (mover: `x`, `y` de 0 a 1, `n` sequência) · `clique` (`x`, `y`) · `rolar` (`d` ±1) · `tecla` (`k`: enter, apagar, espaco, tab, esc, setas, voltar, avancar, telacheia) · `texto` (`s`, até 8 caracteres) · `vol` (`d` ±1) · `ditar` (`on`) · `mao` (`on`). No modo mão, o próprio `mac.html` calcula o cursor e fala direto com o `servidor.py` (inclusive `rolar` com `px` para rolagem suave), sem passar pelo celular.

**Ditado:** usa o reconhecimento de fala do Chrome no Mac (`SpeechRecognition`, pt-BR) e o **microfone do Mac**. Precisa de internet, porque o Chrome manda o áudio para o serviço de fala do Google. As frases prontas são digitadas pelo mesmo caminho do teclado. Não coloca pontuação sozinho.

### Gestos do corpo (detectados no Mac)

| Código | Como fazer | Efeito |
|---|---|---|
| `BRACO_DIREITO_CIMA` | pulso direito acima do nariz | **clique**, se o Mouse estiver ligado |
| `DOIS_BRACOS_CIMA` | os dois pulsos acima do nariz | estrelas brilham |
| `BRACOS_ABERTOS` | pose em T | avatar rosa |
| `INCLINADO_ESQUERDA` / `DIREITA` | inclinar o tronco | bolinha vai para o lado (fora do cinema) |

### Reconexão automática
Se o celular ficar 1 s sem receber nada do Mac, ele fecha a conexão e reconecta sozinho (primeira tentativa em 0,2 s, depois espaçando até 3 s). Se uma tentativa travar por 8 s, recomeça do zero. Os avisos aparecem dentro do VR.

## Desempenho (vídeo fluido)

A câmera, a análise do corpo e da mão e o envio da tela disputam o mesmo processador do Mac. Por isso:

- Enquanto a tela está indo para o VR, o corpo é analisado ~11 vezes por segundo (em vez de 30). Com o mouse pela mão ligado, 5 vezes.
- **🧍 Boneco desligado** no VR: o Mac para de analisar o corpo.
- **🎬 Cinema ligado** no VR: o vídeo da tela prioriza fluidez (filmes). Desligado, prioriza nitidez (texto).
- Para assistir, o melhor é: ✋ Mão desligada, 🧍 Boneco desligado, 🎬 Cinema ligado.

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| VR mostra "🔐 Autorize este celular" | Clique em **Autorizar** no cartão amarelo do Mac |
| VR mostra "Controle indisponível" | A segunda linha diz o que falta (permissão, botão, tela inteira) |
| O mouse não mexe, mas tudo parece ligado | Acessibilidade: desligue e ligue de novo a chave do Terminal e reabra o `Iniciar-VR-Yudi` |
| "Programa de controle não encontrado" | A página foi aberta pelo `python3 -m http.server` antigo. Feche aquele Terminal e use o `Iniciar-VR-Yudi` |
| A página abriu na porta 8001 | Outra janela ainda ocupa a 8000. Funciona igual; feche a antiga quando puder |
| "Código não encontrado" | O número do Mac mudou. Digite o novo |
| O clique cai no lugar errado | Compartilhe a **Tela inteira** do monitor principal (não uma janela ou aba) |
| O vídeo da tela ficou lento ou travando | Desligue ✋ Mão e 🧍 Boneco e ligue 🎬 Cinema. Veja "Desempenho" |
| Sem som no iPhone | Com tela inteira, o som fica no Mac. Use fones ligados ao Mac |
| A cabeça não mexe | Ajustes › Safari › Movimento e Orientação |
| Não conecta na rede da universidade | Algumas redes bloqueiam WebRTC. Teste em casa ou no 4G |

## O que foi testado

- **Funcionou em uso real (Mac + iPhone):** corpo no VR, reconexão automática, tela do Mac no VR.
- **Testado em laboratório, com dois navegadores e o programa em modo simulado:** autorização de aparelho, bloqueio de comandos de aparelho não autorizado, mouse pelo olhar, auto-clique, teclado, barra de botões, token e checagem de origem do `servidor.py`.
- **Testado só com um reconhecedor de fala falso:** o caminho do ditado (botão 🎤 → Mac → texto digitado). O reconhecimento real do Chrome, com microfone, ainda não.
- **Testado com mãos simuladas:** a lógica do mouse pela mão (mover, clique por pinça, rolar, pausa com a mão fechada). O reconhecimento real da mão pela câmera, e os valores de velocidade e sensibilidade, ainda não.
- **Ainda não testado num Mac de verdade:** a parte do `servidor.py` que move o mouse e digita no macOS (CoreGraphics), a permissão de Acessibilidade e o atalho `.command`.

## Limitações conhecidas

- O controle mapeia a tela inteira do **monitor principal**.
- O teclado tem letras, números, ç e pontuação básica. Acentos ainda não.
- Precisão do mouse pela cabeça: aumente a tela com ➕ para alvos pequenos.
- O pareamento usa o servidor gratuito do PeerJS, então precisa de internet no momento de conectar.

## Próximas ideias

- Modo 100% local (https no próprio Mac, sem tiiny e sem internet), bom para sala de aula.
- Arrastar janelas e duplo clique com a mão.
- Acentos e atalhos (copiar, colar, trocar de aba) no teclado.

## Tecnologias
[PeerJS](https://peerjs.com) 1.5.4 · [MediaPipe Tasks Vision](https://ai.google.dev/edge/mediapipe) 0.10.14 · [Three.js](https://threejs.org) 0.160 · Python 3 (só biblioteca padrão)
