#!/usr/bin/env python3
"""Trasfondo en Aminet (util/moni): build/aminet/Trasfondo.lha y Trasfondo.readme, y con --subir por FTP a
main.aminet.net/new. Usa tools/aminet.py de Tachyon (~/Projects/tachyon: comprobaciones de Aminet, remitente). Sube
build/trasfondo-X.Y.Z.lha tal cual (el de la release). Aminet tenía la 2.9.5; la 2.9.13 se subió el 21/11/2026 y la 2.11.7 el
08/12/2026 y las 2.11.8 y 2.11.9 el 26/12/2026 (lo pidió el usuario).

    python3 tools/aminet.py 2.9.13 [--subir]
"""
import ftplib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "Projects/tachyon/tools"))
import aminet as m  # noqa: E402

perfil = {
    "nombre": "Trasfondo",
    "cabecera": [
        ("Short", "Resource monitor on the WB backdrop"),
        ("Author", "FreeMEM"),
        ("Uploader", m.SUBIDOR),
        ("Type", "util/moni"),
        ("Version", None),
        ("Requires", "Workbench running, any 68k"),
        ("Architecture", "m68k-amigaos >= 3.0.0"),
        ("Distribution", "Aminet"),
        ("Kurz", "Systemmonitor auf dem WB-Hintergrund"),
    ],
    "descripcion": """\
Trasfondo is a resource monitor for the Workbench (AmigaOS 3.x), written in
Dash (https://github.com/FreeMEM/dash): a graphical "top" painted on the
backdrop itself, behind the icons and the windows.

In the top right corner of the desktop it shows the date and time, CPU usage
and its history, the Raspberry Pi temperature on a PiStorm (Emu68), free
Chip and Fast memory, the six tasks using the most CPU, the mounted disks,
and the network traffic (and WiFi signal) with any TCP/IP stack.

It also brings optional pieces, each one a separate program:
- TrasfondoBarra: a bar with the time, date, weather, CPU and memory, with a
  panel (clock, calendar, weather, notifications) and quick settings.
- Notifications: the Avisa command and an ARexx port (TRASFONDO).
- Screenshots to PNG with a key.
- TrasfondoDock: a dock with the open programs and the ones you pin; drop a
  Workbench icon on it to pin it.
- TrasfondoVentanas: snapping, maximizing and tiling windows, Alt+Tab,
  without patching the system.
- TrasfondoArchivos: a file manager.
- TrasfondoPrefs: the preferences for all of them.

It speaks English out of the box and Spanish with its catalog.

Requirements:
- AmigaOS 3.0 or later (Kickstart 39), with the Workbench running.
- Any 68k: 68000 code, no FPU needed.
- Native chipset (OCS, ECS, AGA) or a graphics card (CyberGraphX or
  Picasso96).
- About 1.9 MB on disk with every piece; the backdrop takes 136 KB of memory.

Installation: unpack the archive and double-click "Instalar" (the
installer). It asks where to put the Trasfondo drawer and which pieces start
with the Workbench. It also updates itself with one click, and since 2.9.9
it only installs updates signed by its author. It can also be installed,
updated and removed with Hangar (https://hangar.freemem.space).

Source code (MIT licence), issues and every release:
https://github.com/FreeMEM/trasfondo
Website: https://trasfondo.freemem.space

What's new in 2.11.9
--------------------
- VisualPrefs, Plumage and other programs that close the Workbench can apply
  their changes while Trasfondo is running: it quits by itself and comes
  back. Needs screennotify.library (util/libs/ScreenNotify10.lha). Reported
  by Oskis R.P.
- The monitor is no longer drawn on fxPaint's layers panel (reported by
  Ferran Garcia).
- Virtual desktops with PowerWindows: windows no longer stay in front of
  everything (reported by Ferran Garcia).
- Alt+Tab over remote desktop reaches every window (reported by Ferran
  Garcia).

What's new in 2.11.8
--------------------
- Important fix: with PFS3 disks and ENVARC: added to ENV:, files saved to
  disk could be lost on reboot while TrasfondoBarra was running (reported by
  Marcus, marjue12255).
- Removing it with Hangar now really removes its startup icons.

From 2.9.13 to 2.11.7
---------------------
- Dock: right-button menu, stacks, reordering, drawers that open, and
  dropping icons on it while hidden (stacks: Ernesto Laura de la Fuente and
  Ferran Garcia; drawers: Ferran Garcia).
- Click the dots in the bar to change workspace (Ferran Garcia and Santi).
- Closing or iconifying a window no longer jumps to another workspace
  (reported by Ferran Garcia).
- Secure connections say the real reason when they fail, and a certificate
  that cannot be checked can be accepted after a warning, then seen and
  forgotten in TrasfondoPrefs (reported by Ferran Garcia).
- The Prefs drawer of the dock also opens on AmigaOS 3.1 (Santi and Ferran
  Garcia).
- Startup icons in SYS:WBStartup carry the full path of their piece, and
  updating fixes the old ones (reported by Ernesto Laura de la Fuente).
- TrasfondoPrefs no longer hangs at 100 % CPU, nor takes 15-20 s on the
  Windows page, on a PiStorm with Emu68 (reported by Oskis R.P and Ferran
  Garcia).
- Installed with Hangar it needs no Installer.
""",
}
ver = sys.argv[1]
raiz = Path(__file__).resolve().parent.parent
lha = raiz / f"build/trasfondo-{ver}.lha"
texto = m.readme(perfil, ver, "")
errores = m.comprobar(perfil, texto, lha)
if errores:
    sys.exit("No vale para Aminet:\n  " + "\n  ".join(errores))
dest = raiz / "build/aminet"
dest.mkdir(parents=True, exist_ok=True)
(dest / "Trasfondo.readme").write_bytes(texto.encode("latin-1"))
shutil.copyfile(lha, dest / "Trasfondo.lha")
print(texto)
print(dest, (dest / "Trasfondo.lha").stat().st_size)
if "--subir" in sys.argv:
    with ftplib.FTP(m.SERVIDOR, timeout=120) as ftp:
        ftp.login("anonymous", m.SUBIDOR.split()[0])
        ftp.cwd("new")
        for f in ("Trasfondo.lha", "Trasfondo.readme"):
            with open(dest / f, "rb") as h:
                print(ftp.storbinary(f"STOR {f}", h), f)
