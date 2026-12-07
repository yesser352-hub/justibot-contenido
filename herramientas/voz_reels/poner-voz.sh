#!/usr/bin/env bash
# Se corre en el PC de Carol (Git Bash). Uso: bash herramientas/voz_reels/poner-voz.sh semana_2026-12-07
# Genera la voz de Gonzalo, la monta en los reels, y sube los videos con voz a GitHub.
set -euo pipefail
SEM="${1:-semana_2026-12-07}"
cd "$(dirname "$0")/../.."
git pull --ff-only
PY=python; command -v python >/dev/null || PY=python3
$PY -c "import edge_tts" 2>/dev/null || $PY -m pip install --quiet edge-tts
$PY herramientas/voz_reels/poner_voz.py "herramientas/voz_reels/$SEM.json"
git add 2026-12/*/*_voz.mp4
git commit -m "Voz de Gonzalo en los reels de marca ($SEM), hecha en el PC de Carol" || true
git push
echo "ESTADO: LISTO"
