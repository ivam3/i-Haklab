# termux-docker-qemu

## ¿Qué es termux-docker-qemu?

**termux-docker-qemu** es una herramienta de virtualización empaquetada como `.deb` que ejecuta máquinas virtuales Linux **x86_64** con QEMU desde Termux. Resuelve la limitación del kernel de Android (sin `cgroups` ni namespaces para contenedores) arrancando un Linux completo donde **Docker corre dentro del invitado**, con red VirtIO, disco QCOW2, carpeta compartida 9p y escritorio opcional.

Desde la versión **1.0.0** gestiona cuatro perfiles listos para usar:

| Perfil | Sistema | Imagen | Firmware | Usuario | Puerto SSH |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `alpine` | Alpine Linux 3.23.4 | ISO `alpine-virt` | UEFI | `root` | `2222` |
| `ubuntu` | Ubuntu 24.04 LTS | minimal cloud (noble) | UEFI | `ubuntu` | `2223` |
| `kali` | Kali Linux 2026.3 | genericcloud | BIOS | `kali` | `2224` |
| `debian` | Debian 13 (trixie) | genericcloud | BIOS | `debian` | `2225` |

## ¿Para qué es útil la herramienta?

*   **Docker real en Android:** los contenedores se ejecutan en un kernel Linux completo, sin las limitaciones de `proot` o `udocker`.
*   **Laboratorios de ciberseguridad:** Kali Linux con `sudo` sin contraseña, ideal para auditorías y prácticas de pentesting desde el teléfono.
*   **Desarrollo y servidores:** Ubuntu 24.04 y Debian 13 como entornos persistentes para compilar, desplegar servicios o probar aplicaciones.
*   **Aislamiento:** cada perfil tiene su propio disco, credenciales, puertos e instantáneas; borrar uno no afecta a los demás.
*   **Transferencia de archivos:** carpeta compartida entre Termux y el invitado mediante 9p, sin servidores de red externos.
*   **Escritorio opcional:** XFCE dentro de la VM con salida por SDL, VNC o puente TCP, instalable en cualquier momento sin reinstalar el sistema.

## ¿Cómo se instala en Termux?

```bash
# Con i-HakLab:
apt install termux-docker-qemu

# O directamente desde Termux:
pkg install termux-docker-qemu

termux-docker-qemu --version   # 1.0.0
termux-docker-qemu list
```

El `postinst` **no descarga ninguna imagen**: solo deja el launcher y sus recursos en `$PREFIX/share/termux-docker-qemu` (`guest-init.sh`, `x11-setup.sh`, `ashrc.sh`, `answerfile.alpine`) e instala el script `fixer` para reparaciones. Cada VM se crea de forma explícita con `install`, así que `pkg upgrade` nunca borra ni reinicia un invitado existente.

Las dependencias son `openssh`, `wget`, `curl`, `ca-certificates`, `procps`, `coreutils`, `qemu-utils`, `qemu-common`, `qemu-system-x86-64`, `busybox`, `tar` y `xz-utils`. El modo gráfico del lado del host vive en un paquete aparte:

```bash
pkg install termux-docker-qemu-x11
```

## ¿Cómo se usa? (Ejemplos básicos)

**Ejemplo 1: crear una VM (una sola vez por sistema)**

```bash
termux-docker-qemu install ubuntu          # 30 GiB por defecto
termux-docker-qemu install kali --size 40
termux-docker-qemu install debian
```

En los perfiles cloud (Ubuntu, Kali y Debian) el disco se crea desde la imagen oficial y se aprovisiona solo con **cloud-init**: usuario, contraseña aleatoria, clave SSH, `sudo` sin contraseña, red y Docker. El primer arranque tarda **entre 10 y 25 minutos** porque instala Docker dentro del invitado. `install` no arranca el sistema ya instalado: si el disco existe, solo avisa y termina (usar `--force` para recrearlo).

**Ejemplo 2: arrancar y entrar**

```bash
termux-docker-qemu ubuntu          # consola serie (login con usuario y contraseña)
termux-docker-qemu ubuntu ssh      # sesión SSH por clave, sin contraseña
termux-docker-qemu ubuntu ssh 'docker ps'
```

Las credenciales de cada invitado cloud se guardan en `~/.local/share/termux-docker-qemu/<os>/credentials.txt` (modo `600`) y se imprimen al final del `install`:

```
User: ubuntu
Password: 1c6847dd3cdf0b3856ac3cc4a17e0100
SSH key: ~/.ssh/id_termux_qemu
SSH command: termux-docker-qemu ubuntu ssh
```

En Alpine el usuario es `root` y la contraseña se elige durante el instalador interactivo (`setup-alpine`). Para habilitar SSH por clave allí: `termux-docker-qemu alpine ssh-setup`.

**Ejemplo 3: escritorio gráfico**

```bash
termux-docker-qemu ubuntu x11-setup   # instala XFCE dentro del invitado
termux-docker-qemu ubuntu x11 vnc     # VNC en 127.0.0.1:5901
termux-docker-qemu ubuntu x11 sdl     # ventana con Termux:X11
termux-docker-qemu ubuntu x11 tcp     # puente X11 por socat (más ligero)
```

`x11 vnc` no necesita Termux:X11; `sdl` y `tcp` sí (`termux-docker-qemu-x11`, ver `termux-docker-qemu-x11.md`).

**Ejemplo 4: instantáneas del disco**

```bash
termux-docker-qemu ubuntu snapshot antes-de-actualizar
termux-docker-qemu ubuntu snapshots
termux-docker-qemu ubuntu restore antes-de-actualizar
termux-docker-qemu ubuntu snapshot-delete antes-de-actualizar
```

Son instantáneas internas de QCOW2 (solo guardan los bloques modificados). La VM debe estar apagada.

**Ejemplo 5: administración**

```bash
termux-docker-qemu list             # estado de los cuatro perfiles
termux-docker-qemu remove debian    # borra disco, seed e instantáneas (pide confirmación)
termux-docker-qemu ssh-setup ubuntu # muestra la clave y las credenciales
```

**Puertos reenviados (solo en `127.0.0.1`)**

| Servicio | Alpine | Ubuntu | Kali | Debian | Destino |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SSH | `2222` | `2223` | `2224` | `2225` | `22` |
| HTTP | `8080` | `8081` | `8082` | `8083` | `80` |
| FTP | `2121` | `2122` | `2123` | `2124` | `21` |
| App / dev | `8000` | `8001` | `8002` | `8003` | `8000` |
| SOCKS | `1080` | `1081` | `1082` | `1083` | `1080` |
| VNC | `5900` | `5901` | `5902` | `5903` | `5900` |

Todos se pueden cambiar con `QEMU_SSH_PORT`, `QEMU_HTTP_PORT`, `QEMU_FTP_PORT`, `QEMU_APP_PORT`, `QEMU_SOCKS_PORT` y `QEMU_VNC_PORT`. `QEMU_BIND=0.0.0.0` los expone en la red local (mejor usar un túnel SSH).

**Variables de entorno más útiles**

| Variable | Efecto |
| :--- | :--- |
| `QEMU_RAM` | RAM del invitado en MiB (por defecto mitad de `MemTotal+SwapTotal`, tope 4096) |
| `QEMU_SMP` | vCPUs (por defecto `min(nproc, 4)`) |
| `QEMU_CPU` | modelo de CPU (`qemu64` con SSE4.x y sin AVX por defecto) |
| `QEMU_CACHE` | `writeback` (por defecto), `unsafe` o `none` |
| `QEMU_FIRMWARE` | `uefi` o `bios`, si se quiere forzar |
| `QEMU_SSH_KEY` | clave privada (por defecto `~/.ssh/id_termux_qemu`) |
| `QEMU_EXTRA_ARGS` | argumentos extra para `qemu-system-x86_64` |
| `QEMU_PRINT=1` | imprime el comando QEMU ensamblado y sale |

**Docker y carpeta compartida**

Docker queda instalado y habilitado en el primer arranque (`docker ps`, usuario en el grupo `docker`). El volumen compartido se monta en `/termux2<os>` (por ejemplo `/termux2ubuntu`) y se corresponde con `~/.local/share/termux-docker-qemu/<os>/termux2<os>` en Termux. El launcher escribe `screen.txt` en esa carpeta y el invitado ajusta el tamaño de la consola (`stty`) al iniciar sesión.

## Consideraciones Adicionales

*   **Kali y Debian no tienen carpeta compartida:** sus kernels cloud no incluyen los módulos 9p, así que `/termux2kali` y `/termux2debian` no se montan y tampoco se aplica el `stty`. Para pasar archivos usa `scp -P 2224` (Kali) o `scp -P 2225` (Debian), o instala `linux-image-amd64` dentro del invitado.
*   **`install` no arranca la VM:** crea el disco y provisiona. Para usar el sistema: `termux-docker-qemu <os>`. Un `install` repetido sin `--force` solo avisa y sale con código 0.
*   **Alpine es interactivo:** el instalador pide contraseña de `root` y el disco se crea antes de `setup-alpine`. Si abandonas la instalación, el perfil queda con un disco vacío marcado como "already installed"; recupéralo con `install alpine --force`.
*   **AVX desactivado a propósito:** TCG emula AVX/AVX2 de forma incompleta y provoca `Illegal instruction` (Bun, partes de Firefox). Usa `QEMU_CPU=max` solo si lo necesitas y asumes el riesgo.
*   **`QEMU_CACHE=unsafe`** acelera la escritura, pero puede corromper el `.qcow2` si Android mata QEMU.
*   **Rendimiento:** usa `termux-wake-lock` antes de un primer arranque o un `apt upgrade` largo; sin él Android puede suspender el proceso.
*   **Puertos ocupados:** cada perfil tiene su propio offset, pero dos instancias del mismo perfil colisionan; cambia los puertos o detén la otra VM.
*   **Requisitos:** Android con Termux (arm64 recomendado); QEMU emula x86_64 por software (TCG), no hay aceleración KVM. Con 4 GiB de RAM el invitado recibe ~2 GiB.
*   **Actualizaciones:** el paquete nunca toca los discos existentes. `remove` es la única orden que borra datos y siempre pide confirmación (o `--force`).

---
*Nota: Herramienta integrada en el ecosistema i-Haklab para ejecutar Docker y máquinas virtuales Linux x86_64 desde Termux.*
