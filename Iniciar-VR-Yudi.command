#!/bin/bash
# Dê dois cliques neste arquivo para ligar o VR Yudi no Mac.
cd "$(dirname "$0")" || exit 1
exec python3 servidor.py
