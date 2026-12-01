#!/usr/bin/env python3
"""Lanza tests/prueba_menus.dash en FS-UAE con RTG (Workbench 3.2.3), con build/menus en DH0:.

    KS=<rom 3.2.3> DASH=~/Projects/FreeMEMLang python3 tests/prueba_menus.py [SEG:captura.png ...]

Las coordenadas de los menús de Trasfondo van en COORD (MX=..,BY=..): se ajustan mirando una captura.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
dash = Path(os.environ["DASH"])
sys.path.insert(0, str(dash / "tools"))
from emu_run import run_programs, MACHINES   # noqa: E402

SYS = Path(os.environ.get("DASH_EMU_SYS_32_RTG", Path.home() / ".cache/dash-emu/sys32rtg32"))
coord = dict(MX=35, BY=9, EX=50, EY=98, PX=225, PY=98, VX=150, RX=232, RY=30, RY2=48, ESPERA=150)
for par in os.environ.get("COORD", "").split(","):
    if "=" in par:
        k, v = par.split("=")
        coord[k] = int(v)

(raiz / "build").mkdir(exist_ok=True)
env = dict(os.environ, PYTHONPATH=str(dash))
subprocess.run([str(dash / "dash"), "src/menus.dash", "-o", "build/menus", "-q"], cwd=raiz, check=True, env=env)
fuente = (raiz / "tests/prueba_menus.dash").read_text()
for k, v in coord.items():
    fuente = fuente.replace("#{" + k + "}", str(v))
guion = raiz / "build/prueba_menus_hoy.dash"
guion.write_text(fuente)


def preparar(hd):
    shutil.copy(raiz / "build/menus", Path(hd) / "menus")


capturas = [(int(a.split(":")[0]), a.split(":")[1]) for a in sys.argv[1:]] or None
r = run_programs([guion], timeout=150, workbench=True, kickstart=os.environ["KS"], system=str(SYS),
                 extra_config=MACHINES["rtg"]["config"], screenshot=capturas, on_disk=preparar)
print(r[0].output if hasattr(r[0], "output") else r[0])
