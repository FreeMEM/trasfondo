#!/usr/bin/env python3
"""Lanza tests/prueba_piezas.dash en el emulador (AmigaOS 3.1, sin red): dónde van las piezas que faltan y qué dice el
actualizador. No toca GitHub.

    DASH=~/Projects/FreeMEMLang PYTHONPATH=$DASH python3 tests/prueba_piezas.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
DASH = Path(os.environ["DASH"])
sys.path.insert(0, str(DASH / "tools"))
from emu_run import run_programs   # noqa: E402

# (junto a los fuentes, que importa, y compilado como el paquete)
fuente = raiz / "src/_prueba_piezas.dash"
with tempfile.TemporaryDirectory() as tmp:
    prog = Path(tmp) / "prueba_piezas"
    shutil.copy(raiz / "tests/prueba_piezas.dash", fuente)
    try:
        subprocess.run([str(DASH / "dash"), str(fuente), "-o", str(prog)], cwd=raiz / "src", check=True,
                       stdout=subprocess.DEVNULL, env=dict(os.environ, PYTHONPATH=str(DASH)))
    finally:
        fuente.unlink()
    r = run_programs([prog], timeout=120)
print(r[0].output)
sys.exit(0 if "TODO BIEN" in r[0].output else 1)
