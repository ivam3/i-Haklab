# thefuck

## ¿Qué es thefuck?

**thefuck** es un corrector de comandos para la terminal: cuando un comando falla (por un error de tipeo, permisos, `sudo` olvidado, etc.), escribes `fuck` y la herramienta propone el comando corregido. Si aceptas con `Enter`, lo ejecuta directamente en tu shell. En i-Haklab se instala como módulo de Python (`thefuck` vía pip) y `pkg2conf` le aplica los parches necesarios para funcionar en Termux con Python 3.12+ sobre Android.

## ¿Para qué es útil la herramienta?

thefuck es útil para:

*   **Corregir errores de tipeo:** `git statu` → `git status`, `apt instll` → `apt install`.
*   **Recuperar comandos fallidos:** repite la orden con `sudo` cuando falta permiso.
*   **Crear rutas que no existen:** `cd ~/Desktp` → `mkdir -p ~/Desktp && cd ~/Desktp`.
*   **Aprender de los errores:** muestra la corrección antes de ejecutarla, sin escribirla a mano.
*   **Ahorrar tiempo:** una tecla para aceptar, flechas para ver alternativas.

## ¿Cómo se usa? (Ejemplos básicos)

La instalación se hace con el wrapper apt de i-Haklab, que detecta que es un módulo de Python, pide confirmación y luego aplica los parches automáticamente:

```bash
apt install thefuck
```

Al terminar ya puedes usar `fuck`: es un ejecutable en `~/.local/bin`, no hace falta reiniciar la shell ni editar tu configuración.

**Ejemplo 1: Corregir el comando anterior**

```bash
git statu
fuck
```

**Ejemplo 2: Repetir con sudo**

```bash
apt update
fuck
# propone: sudo apt update
```

**Ejemplo 3: Crear la ruta que faltaba**

```bash
cd ~/Documnets
fuck
# propone: mkdir -p ~/Documnets && cd ~/Documnets
```

**Ejemplo 4: Ver alternativas**

Cuando hay varias correcciones posibles, usa las flechas `↑` / `↓` antes de aceptar con `Enter`.

**Ejemplo 5: Verificar la instalación**

```bash
thefuck --version
```

## Reglas propias de i-Haklab

Además de las reglas de thefuck, `pkg2conf thefuck` instala reglas que entienden la sintaxis de i-Haklab (en `~/.config/thefuck/rules/ihaklab_*.py`):

*   **Subcomando mal escrito:** `i-Haklab abot opencode` → `i-Haklab about opencode`, `i-Haklab versoin` → `i-Haklab version`, `i-Haklab 4shar` → `i-Haklab 4share`.
*   **Herramienta mal escrita:** `i-Haklab about opncode` → `i-Haklab about opencode` (usa el índice de manuales en `Tools/Readme`).
*   **Argumento de `show`:** `i-Haklab show alltool` → `i-Haklab show alltools`, `i-Haklab show` → `i-Haklab show alltools`.
*   **Nombre del programa:** `i-haklab about opencode` → `i-Haklab about opencode`.
*   **Paquete mal escrito en apt:** `apt install opncode` → `apt install opencode` (compara contra `Tools/listoftools`).
*   **Sin argumentos:** `i-Haklab` → `i-Haklab help`.

```bash
i-Haklab abot opencode
fuck
# propone: i-Haklab about opencode
```

La lista de subcomandos válidos es la completa: los 31 que aparecen en `i-Haklab help` más los 6 que no figuran ahí pero sí existen en `~/.local/libexec/i-Haklab` (`403bypass.CXC`, `build-uvc-cam`, `fakeID.CXC`, `payvid.CXC`, `ransomux.CXC`, `weechat.CXC`). Las sugerencias no se limitan a la primera coincidencia: muestran todas las que superan el umbral de similitud y también las que empiezan con lo que escribiste, así que `i-Haklab set` ofrece `setapikey`, `setbanner`, `setshell` y `setuser`. Lo mismo aplica a nombres de herramientas (`i-Haklab about open…`) y a paquetes de `apt`.

Las reglas se instalan junto con el paquete y no hace falta activarlas: si el archivo ya existe no se sobrescribe, así que puedes editarlas sin miedo. Para restaurarlas, bórralas y vuelve a ejecutar `pkg2conf thefuck`.

## Consideraciones Adicionales

*   **No usar `fuck --version`:** `fuck` autocorrige el comando anterior; para consultar la versión usa `thefuck --version`.
*   **Funciona en cualquier shell:** `fuck` es un ejecutable en `~/.local/bin` (parte de i-Haklab), no una función ni un alias. Detecta si usas fish, bash o zsh y lee el historial de esa shell, así que no hay que agregar nada a `config.fish` ni a `.bashrc` / `.zshrc`.
*   **Comandos que cambian el entorno:** como un proceso externo no puede modificar tu shell, cuando la corrección es `cd`, `export`, `set`, etc. `fuck` la muestra para que la ejecutes tú (por ejemplo `mkdir -p ~/Desktp; and cd ~/Desktp`).
*   **Parches aplicados por `pkg2conf`:** compatibilidad con Python 3.12+ (`imp`), `distutils`, restricciones de `/proc` en Android (detección de shell, listado de directorios y procesos hijos), detección de shell por `$SHELL` y un guard para que una regla que falle no tumbe la corrección.
*   **Tras actualizar con pip:** si ejecutas `pip install -U thefuck`, vuelve a aplicar los parches con `pkg2conf thefuck`.
*   **Historial:** la corrección usa el último comando del historial de tu shell, así que debe estar habilitado (`set history` en fish, `HISTFILE` en bash/zsh).
*   **Documentación oficial:** https://github.com/nvbn/thefuck
*   **Ayuda:** https://t.me/Ivam3_Bot

---
*Nota: Esta herramienta integra la corrección automática de comandos de thefuck en el ecosistema i-Haklab.*
