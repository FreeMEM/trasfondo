# Trasfondo

*English | [Castellano](README.es.md)*

Resource monitor for the **Commodore Amiga** Workbench (AmigaOS 3.x): a graphical "top" painted on the
backdrop itself, behind the icons and the windows. You can't click it: it just sits there, in the background.

In the top right corner of the desktop it shows:

- The date and time, in the system language.
- CPU usage and its history: the last 60 measurements (two minutes, measuring every 2 s).
- On a PiStorm (Emu68), the temperature of its Raspberry Pi; in orange from 70 °C.
- Free Chip and Fast memory.
- The six tasks using the most CPU.
- The mounted disks: how full each one is and its size.
- The network: what comes in and goes out per second (in KB/s if the stack or the driver gives the bytes; otherwise, in packets), and the WiFi signal if the card gives it. With any
  TCP/IP stack (Roadshow, MiamiDx, AmiTCP...).
- If asked for (TrasfondoPrefs, or `MEMGRAPH` and `NETGRAPH`), the graph of memory in use and the network graph: incoming traffic upwards and outgoing traffic
  downwards, scaled to the maximum in the history.

It measures and updates every 2 seconds, or every 1, 5 or 10 if you prefer (less often, less CPU). The icons stay on top of the panel, as always.

It speaks English out of the box and Spanish with its catalog (`Trasfondo.catalog`, which the installer puts in place): it uses the
language you have chosen in the system's Locale preferences.

![Trasfondo on Coffin R65, over a backdrop picture](docs/captura-coffin.png)

On AmigaOS 3.2.3, 640x256 AGA screen:

![Trasfondo on the AmigaOS 3.2 Workbench, 640x256 AGA screen](docs/captura-aga.png)

On a graphics card (RTG), at 1024x768 and 32-bit colour (top part of the screen):

![Trasfondo on the AmigaOS 3.2 Workbench with RTG at 1024x768](docs/captura-rtg.png)

**Video** (5 min): Trasfondo 0.11 on Coffin R65 with a graphics card: how to install it, everything it shows, how it
updates itself with one click, TrasfondoPrefs and Exchange. On [YouTube](https://youtu.be/asdHx5MZsJA) (also
[in Spanish](https://youtu.be/QyzxsXAyeg4)).

[![Video: Trasfondo 0.11, a resource monitor on your Workbench backdrop](docs/video-en.jpg)](https://youtu.be/asdHx5MZsJA)

## What's new in 2.0

2.0 adds new pieces for the Workbench screen, each one a separate program you can start or not:

- **TrasfondoBarra**: a bar at the top with the time, the date, the weather, the CPU and the memory. Clicking it
  opens its panels: **TrasfondoPanel** (clock, calendar, weather and notifications) and **TrasfondoRapido**
  (quick settings: preferences, network, memory, reboot). The buttons at the bottom of the quick settings are set in
  TrasfondoPrefs, Bar section, "Quick panel" (Ferrán García): `Name=program or drawer`, separated by `|`, up to 8;
  without `:`, the program is in SYS:Prefs. For example, `Scout=SYS:Tools/Scout|Prefs=SYS:Prefs|Locale`. It can be a whole bar at the top or sit inside the
  screen's title bar, on the right, without covering it (TrasfondoPrefs, Bar section, "Style"; or `ESTILO=TITULO`).
  It stays behind the other windows, like the Workbench title bar, or always in front of them ("Depth"; or
  `PROFUNDIDAD=DELANTE`).
  The same section chooses what it shows: the date, the weather, the CPU, the memory and the temperature (the
  time, the notifications and the quick settings button always show).
- **Notifications**: the `Avisa` command (in `C:`) shows a notification at the top right (**TrasfondoAviso**)
  and keeps it in the panel's list. For example, `Avisa "Backup done"`. The bar also has an ARexx port,
  `TRASFONDO`: `ADDRESS TRASFONDO 'NOTIFY TITLE="Backup done" TEXT="12 files"'` leaves a notification, `COUNT`
  says how many there are (in `RESULT`) and `CLEAR` removes them. Programs written in Dash notify with
  `notify(title, text)`.
- **Screenshots** (asked for by JaviTecH): Ctrl + left Alt + S, the camera button in the quick settings, or
  `ADDRESS TRASFONDO 'SCREENSHOT'` save the screen in front as a PNG, named with the date and time
  (`Trasfondo-20261109-192634.png`). They go to `RAM:` unless another folder is set; the key and the folder are
  in TrasfondoPrefs, Bar section. A notification says where the picture went.
- **TrasfondoDock**: a dock with the open programs and the ones you pin, each in an equal box with its icon
  fitted to it. When the mouse is over one, its box lights up and the program's name shows.
  - **Adding**: drag the icon of a program, a drawer or a project from the Workbench and drop it on the dock, where
    you want it.
  - **Icon menu**: right button on an icon (or hold it down): Open, Open another, Show as a stack or as an icon
    (drawers) and Keep in dock or Remove from dock.
  - **Moving**: drag it inside the dock; dragged out of it, it is removed.
  - **Hidden** (TrasfondoPrefs, or `ESCONDER=SI`): it leaves a thin line at the edge and comes back when the mouse
    gets there. To add something while it is hidden, drag the icon to the edge, over the line (it lights up along
    the dock) and drop it: the dock comes out with the icon in that place.

  The right-button menu and dropping on the hidden dock were asked for by the user. Its programs can also be edited in TrasfondoPrefs, Dock section, "Launchers...":
  a list with Add (with the file requester), Remove, Up and Down. In the same section, the gap between the icons
  and the background: the theme's, see-through (the desktop shows and only the icons' plates are left) or an
  R,G,B colour. A pinned drawer can be a **stack**, like AmiDock's subdocks (asked for by Ernesto Laura de la
  Fuente and Ferrán García): choose "Show as a stack" in its menu; clicking it then unfolds what it holds, with
  icons and names, and "Open the drawer" at the bottom. The stack shows what is in the drawer: to add something,
  put it in the drawer. In the list it is written `path|PILA`.
  A drawer (or a disk) opens on the Workbench; if it is already open, its window comes to the front and the icon
  gets its dot (reported by Ferrán García). On AmigaOS 3.0 and 3.1 the Workbench does not let another program open
  a drawer: it opens in TrasfondoArchivos if MUI is there and, if not, a notification explains it (reported by
  Santi). The same goes for the Prefs button and the drawers of the quick settings.
- **VisualPrefs, Plumage and other programs that close the Workbench** to apply their changes: the monitor, the bar, the
  dock and TrasfondoVentanas quit by themselves and come back when the screen opens again (reported by Oskis R.P).
  It needs `screennotify.library` in `LIBS:` (Aminet, `util/libs/ScreenNotify10.lha`; CoffinOS already has it). Without
  it, Trasfondo has to be stopped by hand, as before.
- **TrasfondoVentanas**: any program's windows as on a modern desktop, without patching the system. Dropping a
  dragged window against an edge snaps it: left or right, that half; a corner, that quarter; the top, the whole
  screen. Dragging it away from the edge brings its size back. A double click on the title bar maximizes it and
  another puts it back. A middle click on the title bar (or Ctrl Alt Space) opens the window menu: maximize,
  halves, quarters, front, back, zoom and close. Alt+Tab switches windows with a list. Also keys to maximize, the
  halves and tiling, by hand or automatic, and moving or sizing with Alt and the mouse; moving that way, a frame
  shows where it will snap. Everything can be turned off or changed in TrasfondoPrefs, Windows section. It runs at priority 100 among the
  commodities (CX_PRIORITY tooltype), to see the clicks before MCP or PowerWindows do.
  With AmigaOS 3.2, also **virtual desktops**, as on Linux: Ctrl Alt 1 to 4 switches desktop (the windows of the
  others hide), Ctrl Alt Shift and the number takes the active window there, and Ctrl Alt Shift up or down goes one
  desktop up or down. A notice and the bar show which one you are on; clicking one of the bar's dots goes to that
  desktop (asked for by Ferrán García and Santi). And the **strip mode**, like Niri: each window
  is a column of a strip wider than the screen; new ones come in on the right and the view follows the active one
  (Ctrl Alt left or right switches column, Ctrl Alt R its width). In TrasfondoPrefs: "Desktops" (4; 0 for none),
  "Windows in a strip" and "Desktop keys" (what goes before the number, `ctrl alt`; in an emulator, if Linux or
  Windows take Ctrl Alt and the number, for example `ralt` or `rcommand`, the right Amiga key).
- **TrasfondoArchivos**: a modern file manager, like Linux's Nautilus, drawn in Trasfondo's colours (it needs
  MUI). On the left the places, the disks and the trash; at the top back, forward, up and the path in pieces you
  can click; in the middle a list with sortable columns or icons with thumbnails of pictures. With F3, two panes
  as in Directory Opus: the active one is the source and the other the destination; F5 copies and F6 moves to the
  other. Copying, moving and deleting show a progress bar and can be cancelled; if something already exists, it
  asks. Deleting sends to each disk's trash, and Amiga+Z undoes. Also renaming in place (F2), new drawer,
  filtering (Amiga+F), searching subdrawers (Amiga+B), information with comment and permissions (Amiga+I) and
  drag and drop, icons from the Workbench too. .info files always go with their file. At the bottom, a row of
  buttons with their key underneath ("Copy F5", "Rename F2"...), to use the mouse or the key (asked for by Ferrán
  García); View > Buttons hides it. TrasfondoPrefs, Files section, chooses the style: that row, as in Opus 5, or big
  buttons in two rows, as in Opus 4 (asked for by David Martínez; or `ARCHIVOS_BOTONERA=OPUS4`). It comes pinned to
  the dock (the last icon); removing it from the dock does not put it back. It also opens from the bar's quick
  settings, with the folder button (for those who do not use the dock, Ferrán García's idea).
- **Colours**: the bar, the panels and the dock take their colours from the desktop backdrop, dark or light,
  with six schemes, one of them with the Workbench colours. TrasfondoPrefs shows a preview.
- **TrasfondoPrefs** comes in sections (backdrop, bar, dock, windows, colours and startup). In Startup, ticking
  a piece starts it and makes it start with the Workbench; unticking it stops it and it no longer starts.

The bar, its panels and the dock need a graphics card (RTG, 15 bits or more). The backdrop and the windows
work on any screen.

## Written in Dash

Trasfondo is written entirely in [Dash](https://github.com/FreeMEM/dash), a high-level language for the
Amiga that is translated to C and compiled into a native 68k executable. There is no hand-written C: the backdrop panel is about 1,100
lines of Dash in [src/trasfondo.dash](src/trasfondo.dash), and all the pieces together, about 6,300.

Whatever Dash couldn't do was added to it as functions built into the language (builtins):

- `desktop_canvas`, `desktop_canvas_on_draw`, `desktop_canvas_update`, `desktop_canvas_update_area`: painting on
  the Workbench backdrop, and repainting only what changes.
- `desktop_canvas_veil`, `desktop_canvas_veil_rect`, `desktop_canvas_drawing`: the panel's veil, blended
  with the backdrop only once, and skipping whatever isn't repainted.
- `cpu_start`, `cpu_sample`, `cpu_total`, `cpu_task_name`, `cpu_task_load`: total CPU and the CPU of each task.
- `single_instance` and `break_check`: only one copy running, and stopping it with Ctrl-C.
- `tooltype`, `cx_broker`, `cx_hotkey`, `cx_wait`: a commodity with its tooltypes.
- `disks_read`, `disk_kb`, `disk_free_kb`: the disks, without waiting for a slow one.
- `net_ifs_read`, `net_if_bytes_in`, `net_drivers_read`, `net_driver_read`, `wifi_read`, `wifi_read_device`: the network
  and the WiFi, with a time limit for each query.
- `pistorm_temperature`: the temperature of a PiStorm's Raspberry Pi, asked of its firmware through Emu68.

That way, any other Dash program can use them too.

## Requirements

- **AmigaOS 3.0 or later** (Kickstart 39). It uses `graphics.library` and `layers.library` functions that
  arrived with version 39.
- **Workbench running**: the panel is painted on its backdrop.
- **Any 68k**: the executable is 68000 code and doesn't use an FPU.
- **Native chipset (OCS, ECS, AGA) or graphics card (RTG)**. With RTG it uses `cybergraphics.library` or
  `Picasso96API.library` if they are present.
- **Memory**: the backdrop takes up 136 KB; all the pieces together, about 820 KB on disk.
- **Network and WiFi: any TCP/IP stack.** With Roadshow, incoming and outgoing bytes per second for each
  interface. With another stack (MiamiDx, AmiTCP...), Trasfondo asks the card's driver (the one in
  `DEVS:Networks/` that is in use) and gives packets per second: drivers don't count bytes. The WiFi
  signal has to come from the driver (Emu68's `wifipi.device`, `prism2.device` and others by Neil Cafferkey give it).
  No query waits more than a third of a second: a driver that doesn't answer won't hang the system.

Where it has been tested:

| System | Machine | Screen |
|---|---|---|
| AmigaOS 3.2.3 | Emulated A1200 (FS-UAE), 68020 | AGA, 640x256, 4 colours |
| AmigaOS 3.2.3 | Emulated A1200 (FS-UAE), 68040 | RTG (uaegfx), 1024x768, 32-bit |
| Coffin R65 | Amiberry, 68040 | RTG, 1024x768, backdrop picture |

The network and WiFi part has been tested in the emulator with a fake network driver (signal and packets); not yet
with Roadshow, MiamiDx or a real WiFi card.

Not tested yet: AmigaOS 3.0, 3.1 and 3.9, a real 68000, OCS/ECS and the Workbench without a backdrop
window.

## Installation and use

1. Unpack `trasfondo-2.11.11.lha` (from the
   [releases](https://github.com/FreeMEM/trasfondo/releases) page) into any drawer: you get the `Trasfondo` drawer.
2. Double-click **Instalar** (the installer). It asks where to put the `Trasfondo` drawer with all the pieces
   and which ones start with the Workbench (it puts their icons in `SYS:WBStartup`). It puts **TrasfondoPrefs**
   in `SYS:Prefs`, the `Avisa` command in `C:` and the Spanish catalog in `LOCALE:Catalogs`. If you had an
   earlier version, it removes it.
3. Start it with a double-click, or from the Shell with `run trasfondo`.
4. To stop it, start it again, use Remove in Exchange or press Ctrl-C in its Shell. The backdrop is left
   as it was.

It works without the installer too: copy `trasfondo` and `trasfondo.info` wherever you like, and the `Catalogs` drawer
next to them to have it in Spanish. In `SYS:WBStartup`
it starts by itself; its icon carries the `DONOTWAIT` tooltype, so that the Workbench doesn't sit waiting for it to
finish (without it, it asks "Program has not finished yet. Wait a little longer?").

### Preferences

**TrasfondoPrefs** (in `SYS:Prefs`) sets what is shown, how many tasks, the hotkey, how often it measures, the
background (see-through or solid) and its colour, the corner of the screen the panel goes in (top right by
default; it keeps clear of the bar and the dock), and whether it starts hidden.
**Use** applies them until you reboot and **Save**, for good (`ENV:` and `ENVARC:Trasfondo.prefs`).
Trasfondo, if it is running, changes straight away, without restarting it (the system tells it when they change).
What TrasfondoPrefs sets takes precedence over the icon's tooltypes.

### Updating itself

Since 0.8, Trasfondo checks GitHub for a new version: one minute after starting and then every
hour (every six hours up to 2.3), without waiting or slowing the panel down. If there is one, a green indicator with its number appears next to
"Trasfondo". In TrasfondoPrefs, **Update** downloads it (the loose executables from the release),
checks that it arrived complete and that it is the version it claims to be, keeps the current ones as `.old` and Trasfondo
restarts with the new one. Since 0.9 it also downloads the Spanish catalog; and if your system is in
Spanish and the catalog is missing, it downloads it by itself a minute after starting (this happens to anyone who moves from 0.8 to 0.9 with
the button).

It needs a running TCP/IP stack and AmiSSL; without them it does nothing (and it doesn't start the network: if there is no stack, it waits until there is one). When each check is done it lets go of the network. It only talks to `api.github.com`, and the
**Look for new versions on GitHub** checkbox in TrasfondoPrefs turns it off. Versions up to 0.7 don't have it:
to get to 0.8 you have to install it by hand once.

Since 2.1, the button brings every piece: the backdrop, TrasfondoPrefs, the bar and its panels, the dock, the
windows and the `Avisa` command. Anyone coming from 0.11 or 2.0 gets the new backdrop first, and when it starts it
downloads the missing pieces by itself and puts them next to it, with their startup icons: then you choose in
TrasfondoPrefs which ones start with the Workbench. Pieces that are running keep the old version until they
start again (unticking and ticking them in Startup does it).

### From Exchange

Trasfondo is a commodity: it shows up in Exchange (`SYS:Tools/Commodities/Exchange`). The bar, the dock and the
windows do too: Remove stops them; Hide or Disable hide the bar and the dock, and Show or Enable bring them back.

| Button | What it does |
|---|---|
| Hide | Removes the panel. It keeps measuring: when you show it again, the CPU history is complete. |
| Show | Puts the panel back. |
| Disable | Removes the panel and stops measuring. It uses nothing in the meantime. |
| Enable | Starts measuring again, with an empty history. |
| Remove | Closes it and leaves the backdrop as it was. |

### Tooltypes

They are changed in the icon (Information, in the Icons menu) or given as arguments in the Shell
(`run trasfondo CX_POPKEY="ctrl alt t"`).

| Tooltype | What it does |
|---|---|
| `SHOW=DATE,CPU,TEMP,MEMORY,TASKS,DISKS,NET` | Which sections appear and in what order (DATE is the date and time; TEMP, the PiStorm temperature, which doesn't appear without Emu68). You can add `MEMGRAPH` and `NETGRAPH`, the memory and network graphs, which don't appear by default. For example, `SHOW=CPU,DISKS` shows only the CPU and the disks. Whatever isn't shown isn't measured either. Spanish works too: `MOSTRAR=FECHA,CPU,TEMPERATURA,MEMORIA,TAREAS,DISCOS,RED`. |
| `TASKS=6` | How many tasks it shows (1 to 20). Also `TAREAS=6`. |
| `VOLUMES=Work,Downloads` | Which disks appear, and in that order, even more than eight. Without it, all of them up to eight, except RAM: and empty ones (under 1 MB used, like a freshly formatted "Empty"). Also `UNIDADES=`, and in TrasfondoPrefs, "Disks shown" (asked for by Ferrán García). |
| `CX_POPKEY=ctrl alt t` | Hotkey to hide and show the panel. In the icon it comes in parentheses, switched off: remove them to use it. |
| `INTERVAL=2` | How many seconds between measuring and repainting (1 to 60). |
| `BACKGROUND=SOLID` | Solid background, without the see-through veil: uses less CPU. |
| `COLOR=16,24,32` | Background colour, in red, green and blue (0 to 255). |
| `SEGUNDOS=SI` | The time with seconds, on the backdrop and in the bar (or "Show the seconds" in TrasfondoPrefs). |
| `POSICION=ABAJO_IZQUIERDA` | The panel's corner: `ARRIBA_DERECHA` (top right, the default), `ARRIBA_IZQUIERDA`, `ABAJO_DERECHA` or `ABAJO_IZQUIERDA`. |
| `CX_POPUP=NO` | Starts hidden. |
| `CX_PRIORITY=0` | Priority of the commodity. |
| `DONOTWAIT` | In `WBStartup`, the Workbench doesn't wait for it to finish. |

## How it works

The Workbench fills its backdrop with a function of its own (a layer "hook"). Trasfondo installs its own:
first it calls the Workbench's, which paints the usual backdrop, and then it copies the panel on top. The
icons are painted by the Workbench afterwards, so they stay on top.

On each measurement only the parts of the panel that changed are repainted, without erasing the icons: the area
of the screen is read, whatever differs from the previous panel is an icon, and the new panel is copied only
outside it. The see-through veil is blended with the backdrop only once, not on every measurement.

What it costs, measured in the emulator with the default of one measurement every 2 s: 8% of an A1200 and 11% of
a 68030 with a graphics card (before 0.10, measuring every second, 21% and nearly all of the 68030). It is measured
with `tests/medir_cpu.py`.

The CPU of each task is measured with exec's task-switch hooks, as PM does. It is not an
estimate: it is the real time each task spends on the CPU.

## Known limitations

- On screens with 256 colours or fewer (AGA, ECS, 8-bit RTG) the panel always has a solid background: the
  semi-transparent veil can only be imitated with a dot pattern, which can't be read over a light background.
  Transparency is for RTG at 15 bits or more.
- With a graphics card on the Zorro bus, every repaint reads and writes the card's memory, which is slow over that
  bus: that is where its cost is most noticeable. Measuring less often and the solid background bring it down.
- The position can't be changed yet.
- The bar and the dock are normal windows: another window can cover them.
- If a pixel of an icon matches the colour of the previous panel at that point, it is taken for background and the
  panel paints over it until the Workbench repaints the icon.

## Building

You need Dash and its cross compiler (`m68k-amigaos-gcc`). From the root of this repository:

```bash
DASH=/ruta/a/dash
PYTHONPATH=$DASH $DASH/dash src/trasfondo.dash -o build/trasfondo
```

The icon is generated with `tools/icono.py`, which uses dashweb's icon generator.

## Plan

What's coming (more panels, position and colours through tooltypes, an Aminet package) is in [docs/PLAN.md](docs/PLAN.md).

## Licence

MIT (see [LICENSE](LICENSE)).
