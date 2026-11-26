# Skills de este repo

Las skills están en `.claude/skills/` (instaladas con `npx skills add ... -a claude-code --copy`).
Las versiones exactas (repo + commit) quedan en `skills-lock.json`.

| Skill | Origen | Para qué |
| --- | --- | --- |
| find-skills | vercel-labs/skills | Buscar e instalar otras skills |
| grill-me / grilling | mattpocock/skills | Entrevista a fondo para afinar un plan (`/grill-me`) |
| agent-browser | vercel-labs/agent-browser | Controlar un navegador desde la terminal |
| hyperframes, hyperframes-cli (+ registry, media-use, slideshow, figma, reverse-any-video, style-sampling, remotion-to-hyperframes) | heygen-com/hyperframes | Hacer videos con HTML |
| frontend-slides | zarazhangrui/frontend-slides | Presentaciones HTML animadas (ver `presentacion/`) |

## Presentación del proyecto (`presentacion/`)

- `index.html` es la fuente y usa `assets/`. Después de editarla, ejecuta `python3 build.py` dentro de `presentacion/` para regenerar `Palma-presentacion.html`, el archivo único que se entrega.
- Orden de exposición: 1 Andrés, 2 Mauro, 3 Sebas, 4 Castellanos, 5 Maximiliano. Cada diapositiva lleva abajo el nombre de quien expone.

## Reglas

- **find-skills**: antes de instalar una skill nueva, enseña al usuario qué hace (su SKILL.md y scripts) y pide confirmación. No uses `-g -y` sin permiso. Instala a nivel proyecto: `npx skills add <owner/repo> -s <skill> -a claude-code --copy -y`.
- **hyperframes**: pregunta antes de mandar telemetría (`events`, `feedback`). Por defecto usa `HYPERFRAMES_NO_TELEMETRY=1`.

## Notas para sesiones en la nube

- **agent-browser**: el CLI no viene instalado. Antes de usarlo:
  ```bash
  npm i -g agent-browser
  export AGENT_BROWSER_EXECUTABLE_PATH=$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome | head -1)
  ```
  No ejecutes `agent-browser install`, porque el Chromium ya está instalado. Solo abre sitios que permita la red del entorno.
- **hyperframes**: el CLI se ejecuta con `node .claude/skills/hyperframes/scripts/plugin-cli.mjs <comando>`, que lo descarga con npx. Necesita Node 22+ y FFmpeg, y los dos ya están en el entorno.
- **find-skills**: `npx skills find` necesita acceso a `skills.sh`. El entorno en la nube "andres-" ya lo permite. Ejecútalo con `NODE_USE_ENV_PROXY=1 npx skills find <consulta>`, porque sin esa variable el `fetch` de Node se salta el proxy y la búsqueda sale vacía sin avisar. `npx skills add owner/repo` funciona en cualquier entorno, porque descarga desde GitHub.
- Las cifras de instalaciones de skills.sh se pueden inflar: hay copias de skills famosas en repos desconocidos con más de 1M de instalaciones. Prefiere el repo original y revisa el código antes de instalar.
