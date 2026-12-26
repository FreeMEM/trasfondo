#!/usr/bin/env python3
"""El paquete de Trasfondo 2.0 para Aminet, GitHub y Hangar: el cajón Trasfondo con sus piezas, sus iconos, el
instalador, el manifiesto de Hangar y el .lha.

Hay dos maneras de instalarlo con el mismo .lha:
- A mano (Aminet, GitHub): el guion Trasfondo/Instalar, con el Installer del sistema.
- Con Hangar: trasfondo.readme, en la raíz del .lha (formato 2 de Hangar, docs/FORMATO_PAQUETES.md del servicio).
  Es de tipo "drawer", sin el Installer, que siempre pregunta y no deja instalar sin nadie delante. Lo que hacía el
  guion fuera del cajón va por Hangar, en el bloque de Trasfondo de S:User-Startup, dentro de su transacción:
  TRASFONDO: apunta al cajón; las órdenes Avisa y TrasfondoPrefs, en el Path; ENV:Trasfondo.cajon, para
  TrasfondoPrefs; y Trasfondo/Arrancar (paquete/Arrancar) arranca las piezas cuando se abre el Workbench, en vez de
  los iconos de SYS:WBStartup. Los catálogos valen desde el cajón (PROGDIR:Catalogs).

    python3 tools/paquete.py 2.0          (DASH: la carpeta de Dash, por defecto ~/Projects/FreeMEMLang)
        →  build/paquete/Trasfondo/...,  build/trasfondo-2.0.lha  y los sueltos de la release en build/release

Compila cada pieza con el Dash de $DASH (./dash, Dash 2.0) y hace los catálogos (tools/catalogos.py). Necesita el
lha de 68k (/opt/amiga/bin/lha) para que el archivo guarde bien los atributos.
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "tools"))
from icono import icono, icono_prefs, info, WBTOOL, TOOLTYPES   # noqa: E402
from iconos_wb import cajon, documento, instalador, WBDRAWER, WBPROJECT   # noqa: E402
from leeme import texto80   # noqa: E402

DASH = Path(os.environ.get("DASH", Path.home() / "Projects/FreeMEMLang"))
# fuente → nombre en el Amiga; las que arrancan con el Workbench llevan icono de herramienta y de arranque
PIEZAS = {"trasfondo": "Trasfondo", "barra": "TrasfondoBarra", "panel": "TrasfondoPanel", "aviso": "TrasfondoAviso",
          "rapido": "TrasfondoRapido", "dock": "TrasfondoDock", "ventanas": "TrasfondoVentanas",
          "trasfondoprefs": "TrasfondoPrefs", "avisa": "Avisa", "archivos": "TrasfondoArchivos", "quitar": "Quitar"}
CON_ICONO = ["Trasfondo", "TrasfondoBarra", "TrasfondoDock", "TrasfondoVentanas"]


def situar(icono, x, y):
    """El icono en (x, y) de su cajón (do_CurrentX/Y; sin esto, el Workbench lo coloca donde quiere)."""
    b = bytearray(icono)
    b[58:62] = x.to_bytes(4, "big")
    b[62:66] = y.to_bytes(4, "big")
    return bytes(b)


def compilar(dest):
    env = dict(os.environ, PYTHONPATH=str(DASH))
    for fuente, nombre in PIEZAS.items():
        r = subprocess.run([str(DASH / "dash"), str(raiz / "src" / f"{fuente}.dash"), "-o", str(dest / nombre)],
                           cwd=raiz, env=env, capture_output=True, text=True)
        if r.returncode or "dash1" in r.stdout + r.stderr:
            sys.exit(f"paquete: {fuente}.dash no compila con Dash 2.0:\n{r.stdout}{r.stderr}")
        (dest / nombre).chmod(0o755)


def manifiesto(version):
    """trasfondo.readme para Hangar (formato 2): un paquete "drawer" que no pasa por el Installer."""
    lineas = [
        ("Format", "2"),
        ("Name", "trasfondo"),
        ("Short", "Resource monitor on the WB backdrop"),
        ("Author", "FreeMEM"),
        ("Type", "util/moni"),
        ("Version", version),
        ("Architecture", "m68k-amigaos >= 3.0"),
        ("Requires", "V39"),
        ("Install", "drawer Trasfondo"),
        ("Run", "Trasfondo/Trasfondo"),
        ("Assigns", "TRASFONDO: Trasfondo"),
        ("Startup", "Path TRASFONDO: ADD"),
        ("Startup", "SetEnv Trasfondo.cajon TRASFONDO:"),
        ("Startup", "Run >NIL: Execute TRASFONDO:Arrancar"),
        ("Config", "Trasfondo/Arrancar"),
        # Quitar borra los iconos de arranque que apuntan a este cajón. Lo ejecuta Hangar 0.31.0 o posterior al
        # quitar o reemplazar el paquete; los Hangar de antes no lo conocen y no hacen nada. A secas: es un programa,
        # no un guion, y "Execute TRASFONDO:Quitar" (como en la 2.11.7) no hacía nada y salía con 0
        ("Remove", "TRASFONDO:Quitar"),
        ("Permissions", "network"),
        ("License", "MIT"),
        ("URL", "https://github.com/FreeMEM/trasfondo"),
        ("Charset", "ISO-8859-1"),
    ]
    texto = "".join(f"{k + ':':<14}{v}\n" for k, v in lineas)
    return texto + ("\nTrasfondo pinta un monitor de recursos en el fondo del Workbench, con una barra arriba, un dock y "
                    "teclas para las ventanas.\nInstalado con Hangar: Trasfondo/Arrancar dice qué piezas arrancan con el "
                    "Workbench; las preferencias, en TrasfondoPrefs.\n")


def main():
    version = sys.argv[1] if len(sys.argv) > 1 else "0.0"
    subprocess.run([sys.executable, str(raiz / "tools/catalogos.py")], check=True, env=dict(os.environ, DASH=str(DASH)),
                   stdout=subprocess.DEVNULL)
    dest = raiz / "build/paquete"
    shutil.rmtree(dest, ignore_errors=True)
    caj = dest / "Trasfondo"
    caj.mkdir(parents=True)
    compilar(caj)
    (dest / "Trasfondo.info").write_bytes(situar(info(cajon(), WBDRAWER), 10, 6))
    (caj / "Trasfondo.info").write_bytes(situar(info(icono(), WBTOOL, tooltypes=TOOLTYPES), 90, 6))
    for i, nombre in enumerate(CON_ICONO[1:]):
        (caj / f"{nombre}.info").write_bytes(situar(info(icono(), WBTOOL), 90 + 80 * (i + 1), 6))
    (caj / "TrasfondoPrefs.info").write_bytes(situar(info(icono_prefs(), WBTOOL), 410, 6))
    # el explorador: se abre cuando se quiere (doble clic), no con el Workbench
    (caj / "TrasfondoArchivos.info").write_bytes(situar(info(icono(), WBTOOL), 490, 6))
    # los iconos de proyecto de SYS:WBStartup (su herramienta la pone el instalador, con la ruta donde quedó)
    (caj / "Arranque").mkdir()
    for nombre in CON_ICONO:
        (caj / "Arranque" / f"{nombre}.info").write_bytes(info(icono(), WBPROJECT, herramienta=nombre, tooltypes=["DONOTWAIT"]))
    # el Amiga lee ISO-8859-1: el script y el LEEME, de UTF-8 a Latin-1
    (caj / "Instalar").write_bytes((raiz / "paquete/Instalar").read_text().encode("latin-1"))
    # (con la versión: Arrancar pone al día una vez por versión lo que dejó el Installer en C: y SYS:Prefs)
    (caj / "Arrancar").write_bytes((raiz / "paquete/Arrancar").read_text().replace("@VERSION@", version)
                                   .encode("latin-1"))
    (caj / "Arrancar").chmod(0o755)
    (dest / "trasfondo.readme").write_bytes(manifiesto(version).encode("latin-1"))
    (caj / "Instalar.info").write_bytes(
        situar(info(instalador(), WBPROJECT, herramienta="Installer",
                    tooltypes=["APPNAME=Trasfondo", "MINUSER=AVERAGE", "DEFUSER=AVERAGE"]), 10, 6))
    # (a 80 columnas: en el Amiga no hay que desplazarse de lado para leerlo, tools/leeme.py)
    (caj / "LEEME").write_bytes(texto80((raiz / "README.es.md").read_text()).encode("latin-1", "replace"))
    (caj / "LEEME.info").write_bytes(situar(info(documento(), WBPROJECT, herramienta="SYS:Utilities/MultiView"), 10, 60))
    shutil.copy(raiz / "LICENSE", caj / "LICENSE")
    # los catálogos (tools/catalogos.py), con el nombre del idioma en Latin-1: Catalogs/español/Trasfondo.catalog.
    # Junto a las piezas valen tal cual (PROGDIR:Catalogs); el instalador los copia además a LOCALE:Catalogs
    cats = os.fsencode(raiz / "build/Catalogs")
    for idioma in os.listdir(cats):
        os.makedirs(os.path.join(os.fsencode(caj), b"Catalogs", idioma))
        shutil.copy(os.path.join(cats, idioma, b"Trasfondo.catalog"),
                    os.path.join(os.fsencode(caj), b"Catalogs", idioma, b"Trasfondo.catalog"))
    lha = raiz / f"build/trasfondo-{version}.lha"
    lha.unlink(missing_ok=True)
    ficheros = [os.path.relpath(os.path.join(d, f), os.fsencode(dest))
                for d, _, fs in os.walk(os.fsencode(caj)) for f in fs]
    subprocess.run([b"/opt/amiga/bin/lha", b"ao5q", b"--system-kanji-code=latin1", b"--archive-kanji-code=latin1", os.fsencode(lha), b"trasfondo.readme", b"Trasfondo", b"Trasfondo.info"]
                   + sorted(ficheros), cwd=dest, check=True)
    print(lha)
    # los sueltos de la release, para el botón Actualizar (src/actualizar.dash): las piezas, el catálogo en castellano
    # y el icono de arranque con un hueco donde el actualizador pone la ruta de cada pieza
    rel = raiz / "build/release"
    shutil.rmtree(rel, ignore_errors=True)
    rel.mkdir()
    shutil.copy(lha, rel)
    for nombre in PIEZAS.values():
        shutil.copy(caj / nombre, rel / ("trasfondo" if nombre == "Trasfondo" else nombre))
    shutil.copy(os.path.join(cats, b"spanish", b"Trasfondo.catalog"), rel / "Trasfondo-espanol.catalog")
    (rel / "Arranque.info").write_bytes(info(icono(), WBPROJECT, herramienta="@@HERRAMIENTA@@", tooltypes=["DONOTWAIT"]))
    # las firmas, para las notas de la release (tools/firmar.py: sin ellas Actualizar no baja nada)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import firmar
    (rel / "FIRMAS.txt").write_text(firmar.firmas(version, rel))
    print(rel)
    print("Pega build/release/FIRMAS.txt en las notas de la release (no lo subas como fichero)")


if __name__ == "__main__":
    main()
