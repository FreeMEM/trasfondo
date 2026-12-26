#!/usr/bin/env python3
"""Lanza tests/prueba_cerrar_wb.dash en un Amiga con tarjeta gráfica (AmigaOS 3.2) con las cuatro piezas.

    DASH=~/Projects/FreeMEMLang SCREENNOTIFY=.../screennotify.library python3 tests/prueba_cerrar_wb.py [captura.png]

screennotify.library es la de Aminet (util/libs/ScreenNotify10.lha). Pide además $DASH_KICKSTART_32 y
$DASH_EMU_SYS_32_RTG. Compila antes las piezas con ese Dash, en build/cerrar.
"""

import os
import subprocess
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
dash = Path(os.environ["DASH"])
salida = raiz / "build/cerrar"
salida.mkdir(parents=True, exist_ok=True)
piezas = {"trasfondo": "Trasfondo", "barra": "TrasfondoBarra", "dock": "TrasfondoDock", "ventanas": "TrasfondoVentanas"}
orden = [sys.executable, str(dash / "tools/emu_run.py"), "--machine", "rtg", "--workbench", "--timeout", "100",
         "--lib", os.environ["SCREENNOTIFY"]]
for fuente, nombre in piezas.items():
    subprocess.run([str(dash / "dash"), f"src/{fuente}.dash", "-o", str(salida / nombre), "-q"], cwd=raiz, check=True,
                   env=dict(os.environ, PYTHONPATH=str(dash)))
    orden += ["--file", str(salida / nombre)]
if len(sys.argv) > 1:
    orden += ["--screenshot", "45", sys.argv[1]]
sys.exit(subprocess.run(orden + [str(raiz / "tests/prueba_cerrar_wb.dash")]).returncode)
