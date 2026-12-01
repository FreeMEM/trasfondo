# TrasfondoMenus: los menús de Intuition con otra cara (plan)

Idea de Israel Ortuño (amigatronics.com, 2026-11-30): que Trasfondo "absorba" MagicMenu. Mandó una foto de unos
menús oscuros en la barra del Workbench ("UHCTools", "Power" › "Reboot"). Rama `menus` (worktree
`.worktrees/menus`). Nada hacia fuera (push, versión, web, Telegram) sin el usuario.

## Qué hace MagicMenu y qué se toma

| MagicMenu | TrasfondoMenus |
|---|---|
| Dibuja él los menús de cualquier programa, con su aspecto (3D, sombra) | Los dibuja Trasfondo con su tema (`tema.dash`): fondo oscuro, acento, esquinas, la letra del sistema |
| Menús desplegables en la barra de la pantalla | Modo `BARRA` (el de serie): los títulos del programa en una barra arriba, como la foto de Israel |
| Menús emergentes junto al puntero | Modo `PUNTERO`: los títulos como primer nivel junto al puntero, las opciones como submenús |
| Pulsar y soltar abre y deja el menú abierto (sin mantener el botón) | Igual: si se suelta enseguida, el menú se queda abierto hasta otro clic; si se mantiene, al soltar se elige |
| Teclado: flechas, Return, Esc | Igual, y una tecla para abrir los menús de la ventana activa sin ratón (`TECLA_MENUS`) |
| Atajos de teclado (Amiga+tecla) | Los sigue haciendo Intuition; en el menú se ven a la derecha |
| Marcas, opciones apagadas, separadores, submenús | Igual: ✓ en las marcadas, gris en las apagadas, raya en los separadores, ▸ en las que tienen submenú |

## Cómo, sin parchear el sistema

Como TrasfondoVentanas: una commodity, en Dash, sin `@native` ni `@c` y sin tocar Dash en la primera versión.

1. **Leer el menú.** `wm_id` es la dirección de la `struct Window`. Con `peek_long`, `peek_word` y `peek_byte` se
   recorre `Window->MenuStrip`: `Menu` (título, si está activo), `MenuItem` (texto de su `IntuiText`, `Flags`:
   CHECKIT, CHECKED, ITEMENABLED, COMMSEQ y su tecla, `SubItem`). Un elemento sin texto es un separador (la raya de
   GadTools es una imagen). Se lee al pulsar, sin guardarlo: el programa puede cambiar sus menús cuando quiera.
2. **Quedarse el botón derecho solo cuando toca.** `cx_key_add("rawmouse mouse_rightpress")` se come la pulsación.
   Se pone solo mientras la ventana activa está en el Workbench, la pantalla del Workbench está delante, tiene menús
   y no tiene `RMBTRAP` (la usan los programas que manejan el botón derecho ellos: MUI, juegos, menús contextuales).
   Se comprueba otra vez al pulsar; si ya no toca, se quita el filtro y se repite la pulsación (`input_button`).
3. **Dibujar.** Una ventana sin bordes por nivel (barra, menú, submenú), como el menú de ventana de
   TrasfondoVentanas (`m_pintar`), con los colores del tema.
4. **Entregar la opción elegida.** Primera versión: se repite la elección a Intuition con el ratón simulado
   (`input_move`, `input_button`: botón derecho en el título, a la opción y a la subopción, soltar, y el puntero
   vuelve a su sitio). Así Intuition hace todo lo suyo: marcar y desmarcar (CHECKIT, MutualExclude), MENUVERIFY,
   NextSelect y el mensaje MENUPICK. Lo malo: su menú se ve un instante.
5. **Segunda versión (con Dash).** Pedir a la sesión `dash` un builtin que mande el MENUPICK directamente, como hace
   MagicMenu (`wm_menu_pick(id, código)`, con MENUVERIFY y las marcas): sin parpadeo. También MUI (menús que se hacen
   al pulsar) y las pantallas que no son el Workbench.

## Fases

| Fase | Qué | Cómo se comprueba |
|---|---|---|
| F1 | Leer el menú de una ventana ajena | Un programa de prueba con menús (`menu_create`: marcas, apagadas, separador, submenú, atajo) y TrasfondoMenus escribe lo que lee en un fichero; se compara |
| F2 | Pintar la barra y los menús, moverse con el ratón y las teclas | Capturas en el emulador (3.2.3 con RTG y Coffin) |
| F3 | Botón derecho y entrega a Intuition | El programa de prueba apunta la opción que recibe y si la marca cambió |
| F4 | Ajustes: `MENU_MODO` (BARRA o PUNTERO), `TECLA_MENUS`, `MENUS=NO`; página en TrasfondoPrefs, catálogo, docs | Capturas; `prueba_prefs` |

## Límites conocidos (primera versión)

- Solo en la pantalla del Workbench; en las demás, los menús de siempre.
- Ventanas con `RMBTRAP` (MUI y otras): sus menús de siempre.
- El menú de Intuition asoma un instante al elegir (hasta la segunda versión).
- Menús hechos con imágenes en lugar de texto: se ven como separadores.
- Si MagicMenu u otro parche de menús está puesto, no se usa (los dos se pelearían por el botón derecho).

## Estado (2026-12-01)

Hecho en `src/menus.dash` (F1, F2 y F3, modo barra). Prueba: `tests/prueba_menus.py` (FS-UAE con RTG, 3.2.3), que
recorre una ventana con menús:
- Botón mantenido, Proyecto › Exportar › PNG: el programa recibe la opción 41.
- Clic rápido (los menús se quedan abiertos) y clic en Ver › Rejilla: recibe la 21 y la marca queda puesta.
- Clic rápido, Ver (se ve la marca ✓) y Esc: se cierran sin elegir.
- Una ventana con RMBTRAP: el botón derecho le llega a ella, sin los menús de Trasfondo.
`TRAZA=SI` escribe lo que hace en `DH0:menus.log` (solo para probar).

Sin probar: Coffin y una pantalla de paleta (los colores de los lápices del Workbench), ventanas del propio
Workbench (cajones), junto a TrasfondoVentanas y TrasfondoBarra, y en un Amiga de verdad. Falta F4 (modo puntero,
página en TrasfondoPrefs, catálogo, paquete).
