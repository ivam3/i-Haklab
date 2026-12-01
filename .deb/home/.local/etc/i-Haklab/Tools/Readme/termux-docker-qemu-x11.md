# termux-docker-qemu-x11

## ¿Qué es termux-docker-qemu-x11?

**termux-docker-qemu-x11** es el paquete complementario de `termux-docker-qemu` que aporta **el lado host de los modos gráficos** en Termux: el servidor **Termux:X11**, el puente `socat`, `xdotool`, `xrandr` y el gestor de ventanas `xfwm4`. No contiene ningún escritorio ni instala nada dentro de la máquina virtual.

El escritorio del invitado (XFCE) se instala aparte, desde dentro de la VM, con `termux-docker-qemu <os> x11-setup`.

## ¿Para qué es útil la herramienta?

*   **Habilita los modos `sdl` y `tcp`:** sin este paquete solo funcionan la consola serie, SSH y VNC.
*   **Arranque controlado del servidor X:** `start` abre la app Termux:X11 y lanza `termux-x11 :0`; `stop` lo cierra.
*   **Diagnóstico rápido:** `check` muestra qué componentes del stack gráfico faltan y en qué paquete vienen.
*   **Resolución y pantalla completa:** `xrandr` adapta el tamaño del escritorio del invitado y `xdotool` permite alternar la ventana a pantalla completa.
*   **Sin dependencias pesadas en el paquete base:** quien solo use Docker por SSH no necesita nada de esto.

## ¿Cómo se instala en Termux?

```bash
# Con i-HakLab:
apt install termux-docker-qemu-x11

# O directamente desde Termux:
pkg install termux-docker-qemu-x11

termux-docker-qemu-x11 check
```

Las dependencias son `x11-repo` (se activa solo), `termux-x11-nightly`, `socat`, `xdotool`, `xorg-xrandr`, `xfwm4` y `curl`. Los escritorios completos de Termux (`termux-desktop-xfce`, `termux-desktop-bspwm`) aparecen solo en `suggests`: no son necesarios y, si están instalados, el launcher reutiliza su servidor `termux-x11` en lugar de abrir otro.

Para los modos `sdl` y `tcp` también hace falta la **app Termux:X11** instalada en Android (APK oficial del proyecto, misma versión que `termux-x11-nightly`); el paquete solo aporta el servidor de línea de comandos.

## ¿Cómo se usa? (Ejemplos básicos)

**Ejemplo 1: comprobar el stack gráfico**

```bash
termux-docker-qemu-x11 check
```

```
COMPONENT          STATE      PACKAGE
Termux:X11         ok         termux-x11-nightly
socat              ok         socat (x11 tcp mode)
xdotool            ok         xdotool (fullscreen)
xrandr             ok         xorg-xrandr (resolution)
xfwm4              ok         xfwm4 (optional window manager)
```

Además avisa si la app Termux:X11 está corriendo y si existe el socket `$PREFIX/tmp/.X11-unix/X0`.

**Ejemplo 2: arrancar y parar el servidor X**

```bash
termux-docker-qemu-x11 start   # abre la app y lanza termux-x11 :0
termux-docker-qemu-x11 stop    # detiene ese servidor
```

**Ejemplo 3: escritorio completo en Ubuntu (SDL)**

```bash
termux-docker-qemu ubuntu x11-setup      # instala XFCE dentro del invitado
termux-docker-qemu ubuntu ssh 'sudo reboot'
termux-docker-qemu-x11 start
termux-docker-qemu ubuntu x11 sdl
```

**Ejemplo 4: modo TCP (el más ligero)**

```bash
termux-docker-qemu ubuntu x11 tcp
# dentro del invitado:
source /termux2ubuntu/x11_env.sh         # exporta DISPLAY=10.0.2.2:0
xfce4-terminal &
```

**Ejemplo 5: VNC sin Termux:X11**

```bash
termux-docker-qemu ubuntu x11 vnc
# conectar cualquier cliente VNC a 127.0.0.1:5901
```

**Qué aporta el paquete a cada modo**

| Modo | ¿Necesita este paquete? | Qué aporta |
| :--- | :--- | :--- |
| `x11 sdl` | Sí | Termux:X11, `virtio-vga-gl`, `xdotool`, `xrandr`, `xfwm4` |
| `x11 tcp` | Sí | Termux:X11 y el puente `socat` hacia el socket X11 |
| `x11 vnc` | No | Nada: QEMU sirve el framebuffer del invitado por VNC |

## Consideraciones Adicionales

*   **No instala el escritorio del invitado:** `x11-setup` es quien añade XFCE dentro de la VM (autologin, `vblank_mode=off`, `xfwm4 --replace`).
*   **Kali y Debian sin 9p:** en esos perfiles no existe `/termux2<os>/x11_env.sh` porque su kernel cloud no monta la carpeta compartida; en modo `tcp` exporta `DISPLAY=10.0.2.2:0` a mano o usa `sdl`/`vnc`.
*   **El paquete es stateless:** `preinst` solo exige ejecutarse como usuario normal (no root); `prerm` y `postrm` no detienen servidores X ni tocan las VMs.
*   **Desinstalarlo no borra nada:** los discos, credenciales y escritorios de los invitados quedan intactos en `~/.local/share/termux-docker-qemu`.
*   **`vnc` es la vía de menor consumo** (sin Termux:X11 ni renderizado de ventanas), y `tcp` la más ligera de las que usan X11.
*   **El `postinst` no arranca servicios:** solo verifica el stack, instala el helper `fixer` y muestra el quick start.

---
*Nota: Complemento gráfico del ecosistema i-Haklab para los modos SDL y TCP de `termux-docker-qemu`.*
