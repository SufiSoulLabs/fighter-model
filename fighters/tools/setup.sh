#!/bin/bash
# An empty machine ready for this project: bash fighters/tools/setup.sh WORK   then use WORK/py/bin/python everywhere. No graphics card needed.
# Versions are the ones everything here was made with (26 December 2026, Python 3.13). The browser tests need Playwright with Chromium, which Claude's cloud machine already has.
set -e; W=${1:?where to put it}; mkdir -p "$W"; [ -d "$W/py" ] || python3 -m venv "$W/py"
"$W/py/bin/python" -m pip install -q numpy==2.5.3 jax==0.12.2 optax==0.2.9 c3d==0.6.0 opencv-python-headless==5.1.0.95 remotezip pymupdf fast-simplification
"$W/py/bin/python" -c "import numpy, jax, optax, c3d, cv2, remotezip, pymupdf; print('ready', jax.__version__)"
