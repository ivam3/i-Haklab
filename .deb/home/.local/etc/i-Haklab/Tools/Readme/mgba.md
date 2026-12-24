# mGBA

## ¿Qué es?

**mGBA** es un emulador de Game Boy Advance (también compatible con Game Boy y
Game Boy Color). En Termux se instala el paquete `mgba`, que usa la interfaz
SDL y se ejecuta bajo **Termux:X11**.

## Qué configura i-Haklab

La integración automatiza el uso del **teclado físico** en Termux:X11. No
incluye soporte para mandos de juego: Termux:X11 descarta los eventos de
gamepad.

### Antes de instalar: `preconf mgba`

El wrapper de `apt` de i-Haklab ejecuta `preconf mgba` antes de instalar el
paquete. Este paso:

1. Instala las dependencias que falten:
   - `termux-x11-nightly` (o `termux-x11`): servidor X y preferencias de
     Termux:X11.
   - `xorg-xkbcomp`: volcado y carga del keymap de X.
   - `xdotool`: foco de ventana y liberación inicial de modificadores.
   - `python`: helpers de remapeo y vigilancia de modificadores.
2. Activa el modo de scancodes de Termux:X11:

   ```bash
   termux-x11-preference preferScancodes:true
   ```

   Sin `preferScancodes`, Termux:X11 envía las teclas imprimibles como eventos
   de texto (`press` + `release` instantáneos) y mGBA no las detecta como
   mantenidas.

### Después de instalar: `pkg2conf mgba`

`pkg2conf mgba` configura mGBA y crea los archivos auxiliares:

* Actualiza la sección `[gba.input.SDLK]` de `~/.config/mgba/config.ini` con
  los códigos SDL de flechas, `Space`, `K`, `L`, `I`, `Enter` y `Q`. Conserva
  el resto de la configuración; si hay cambios guarda una copia
  `config.ini.bak.ih-<fecha>`.
* Crea `~/.local/share/mgba-x11/remap.py` para remapear en el keymap de X:
  `W/A/S/D` → flechas y `J` → espacio.
* Crea `~/.local/share/mgba-x11/modguard.py`, que libera Alt/Ctrl/Shift/Super
  atascados mientras la ventana de mGBA tiene el foco.
* Crea el lanzador `~/.local/bin/mgba` (con prioridad sobre
  `$PREFIX/bin/mgba`), que aplica el remapeo y el guardián mientras mGBA
  corre, reaplica el keymap si Termux:X11 lo reinicia y restaura el keymap
  original al salir.
* Vuelve a aplicar `preferScancodes:true` por si se ejecuta manualmente.

## Mapeo de teclado

| Botón GBA | Tecla física |
| --- | --- |
| Cruceta | `W` / `A` / `S` / `D` o flechas |
| A | `J` o `Espacio` |
| B | `K` |
| L | `L` |
| R | `I` |
| Select | `Q` |
| Start | `Enter` |
| E | Sin uso |

`W/A/S/D` y `J` se traducen a flechas y espacio en el keymap de X. Esto permite
que en mGBA funcionen a la vez las flechas y WASD, y `Espacio` y `J`, ya que
mGBA solo permite una tecla por botón.

## ¿Cómo se usa?

Instala mGBA con el wrapper de i-Haklab:

```bash
apt install mgba
```

El wrapper ejecuta `preconf mgba` antes de instalar y `pkg2conf mgba` después.
Si el paquete ya estaba instalado o quieres reaplicar la configuración:

```bash
pkg2conf mgba
```

Inicia Termux:X11 y ejecuta una ROM con el lanzador:

```bash
mgba ~/Desktop/mi-juego.zip
```

El lanzador usa `--scale 4` por defecto. Puedes cambiarlo con la variable
`MGBA_SCALE`, por ejemplo `MGBA_SCALE=3 mgba juego.zip`, o pasar tus propias
opciones de escala/pantalla completa (`--scale`, `--fullscreen`, `-f`, etc.).
Las opciones `-h`, `--help`, `--version` y `-v` se pasan directamente a mGBA.

Si el servidor X no está disponible, el lanzador ejecuta mGBA normalmente sin
tocar el keymap.

### Archivos que usa

| Ruta | Uso |
| --- | --- |
| `~/.local/bin/mgba` | Lanzador con remapeo y restauración del keymap |
| `~/.local/share/mgba-x11/remap.py` | Genera el keymap modificado |
| `~/.local/share/mgba-x11/modguard.py` | Libera modificadores atascados |
| `~/.config/mgba/config.ini` | Configuración de mGBA (sección `[gba.input.SDLK]`) |
| `~/.cache/mgba-x11-keymap.bak` | Copia del keymap original mientras corre mGBA |
| `~/.cache/mgba-x11-keymap.mod.xkb` | Keymap modificado temporal |

## Solución de problemas

* **Las teclas no mueven el juego o solo funcionan en la pantalla de título**:
  comprueba que Termux:X11 use scancodes:

  ```bash
  termux-x11-preference list | grep preferScancodes
  ```

  Debe mostrar `"preferScancodes"="true"`. Si acabas de cambiarlo, reinicia
  Termux:X11 y vuelve a ejecutar `pkg2conf mgba`.

* **No se usa el lanzador**: comprueba que `~/.local/bin` esté antes que
  `$PREFIX/bin` en `PATH`:

  ```bash
  type -a mgba
  ```

  La primera ruta debe ser `~/.local/bin/mgba`.

* **El teclado deja de responder tras cambiar de app**: mGBA ignora todas las
  teclas mientras haya un modificador pulsado. `modguard.py` libera
  Alt/Ctrl/Shift/Super mientras mGBA tiene el foco; si el problema persiste,
  pulsa y suelta los modificadores o reinicia Termux:X11.

* **El keymap quedó remapeado tras cerrar mGBA de forma anormal**: restaura la
  copia original o reinicia Termux:X11:

  ```bash
  xkbcomp -w 0 ~/.cache/mgba-x11-keymap.bak "${DISPLAY:-:0}"
  ```

* **Mando de juego**: esta integración solo configura el teclado físico. Los
  eventos de gamepad no son reenviados por Termux:X11.

---
*Nota: Herramienta integrada en el ecosistema i-Haklab.*
