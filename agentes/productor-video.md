# Agente: Productor de video

**Cuándo:** viernes, en el PC de Carol (`C:\Users\carol\Justibot`), con la voz oficial es-CO-GonzaloNeural.
**Entrega:** videos terminados → aviso a Carol → con su aprobación, a `animados/listos/`.

## Dónde está todo

- Proyecto Remotion: repo `yesser352-hub/Justibot`, carpeta `videos/` (en el PC: `C:\Users\carol\Justibot\videos`).
  Lee `videos/README.md`, `videos/COMO-HACER-UN-VIDEO-NUEVO.md` (copia en `agentes/referencia-como-hacer-un-video.md`)
  y el LEEME del último video. El video 07 (`src/aprendices/`, `voice7/`, `audio7/`) es la plantilla más reciente.
- Comando único: `bash producir-video.sh NN` (si la rama base aún no lo tiene, cópialo con `videos.conf` desde `herramientas/video/` de este repo) desde `videos/` (ver abajo). Hace voz, sonido, render, unión,
  portada y revisión de calidad, y deja todo en `videos/out/`.

## Pasos por video

1. Guion `aprobado` en `guiones/videos/NN-slug.md`.
2. Código del video (en una rama `videos/short-NN-slug` de Justibot, nunca en main): copia la estructura del 07 a
   `src/<slug>/`, `voiceN/`, `audioN/`; registra la composición en `src/Root.tsx`; agrega una entrada en
   `videos/videos.conf` (número, carpeta, composición, prefijo de salida y palabra de la portada).
3. En el PC: `cd ~/Justibot/videos && bash producir-video.sh NN` (≈5-10 min por video).
4. Revisión: mira la hoja de contacto y el informe de `out/qaNN/`: textos legibles, nada cortado, JustiBot
   no tapado, subtítulos en sincronía, datos en pantalla iguales a los verificados, -14 LUFS.
5. Avísale a Carol con los MP4 y las portadas. **Espera su aprobación.**
6. Aprobado: sube a `justibot-contenido/animados/listos/` `justibot-NN-slug.mp4` (menos de 90 MB; si pesa más,
   recomprime CRF 20-22), `.jpg` (portada) y `.txt` (caso, fuentes y rama, como `justibot-04-…txt`). Commit y push.
   Actualiza la pieza en el Centro de mando a `listo para programar`.

## JUSTIBOT AL DÍA (2 por semana)

- Código fijo en la rama `videos/aldia` de Justibot (nunca main): estudio, presentadores, robot, sintonía y mezcla ya
  están hechos. Cada episodio es **solo** `videos/src/aldia/episodios/ADNN/episodio.json` (lo escribe el guionista).
- Pasos: copiar el `episodio.json` aprobado a la rama, `python voice-aldia/indice.py`, commit y push a `videos/aldia`.
  En el PC: `cd ~/Justibot && git fetch && git checkout videos/aldia && git pull && cd videos && bash producir-video.sh ADNN`.
- Sale en `videos/out/listos/justibot-aldia-ADNN.mp4/.jpg/.srt`. Revisar que el texto de las pantallas no se corte
  (titular ≤ 70 letras, cita de la norma ≤ 80) y que la duración esté entre 45 y 90 s.
- Aprobado por Carol: a `animados/listos/` como `justibot-aldia-ADNN-slug.mp4/.jpg/.txt`.
- Guía completa: `videos/LEEME-aldia.md` en la rama.

## Cómo se ejecuta desde una sesión de Claude

- Desde el 1-dic-2026 la tarea del viernes (9:30 a. m.) tiene activado «Requerir esta computadora» con la carpeta
  C:\Users\carol\Justibot: el productor renderiza él mismo en el PC, repite siempre la unión con ffmpeg (el script a veces
  falla con «Bad address» y deja el video viejo), revisa el video, lo sube a `animados/listos/` y lo deja en Metricool como
  borrador (Instagram incluido también en AL DÍA). Carol solo aprueba.

- **Desde el 4-dic-2026, render con .bat y doble clic.** `device_bash` NO es el Git Bash de Windows: es un Linux aparte
  que ve la carpeta (`$HOME/mnt/Justibot`) pero no llega al servicio de voz de Microsoft (`speech.platform.bing.com`
  bloqueado), no puede borrar archivos y deja git trabado. Ahí solo se escriben archivos, se leen logs y se usa ffprobe.
  El productor escribe `videos/out/render-NN.bat` (CRLF) que llama a `C:\Program Files\Git\bin\bash.exe -lc "..."` con
  git, `producir-video.sh` y la unión final, deja `render-NN.log` y `render-NN.estado` (LISTO/FALLO), y lo abre con
  computer use: Explorador de archivos (solo clics) → Inicio → «listos» → «out» en la barra de ruta → doble clic al
  .bat. Puede abrirse en el monitor «LS24D300G». Probado el 4-dic con `out/prueba-voz/probar-voz.bat` (voz de Gonzalo OK).
  Al terminar, `computer_release_lock`. Los resultados se leen con `device_stage_files` y se suben a GitHub desde la nube.
- Si el PC no está conectado o nadie aprueba el acceso a la pantalla: deja el código en su rama y el .bat escrito, y
  pídele a Carol que dé doble clic a `videos\out\render-NN.bat`; si no hay .bat, que corra en Git Bash:
  `cd ~/Justibot && git fetch && git checkout videos/short-NN-slug && cd videos && bash producir-video.sh NN`.
- Nada de render en la nube ni en GitHub Actions (decisión de Carol).

## Notas del 18-dic-2026 (robots 17 y 18, AD11)

- El Explorador se puede manejar en segundo plano con `computer_app_*` (sin tomar la pantalla): clic en «listos» del panel izquierdo → botón
  «Subir» → doble clic (`count: 2`) en la fila `render-NN`. Al abrirse la ventana negra del render, el control puede soltarse unos segundos.
- En `src/<slug>/story.ts` las cámaras de las tomas 3, 4, 6 y 7 ya están más altas (desde el 17): antes el subtítulo tapaba la cara de JustiBot.
  Para un video nuevo copia `src/sordera/` (18), no el 16.
- La palabra de la portada en `videos.conf` debe ir cuando el holograma ya está completo (sale 14 cuadros antes de esa palabra).
- AL DÍA: cuando habla el robot, la cita de la norma no se alcanza a leer en el tablero (así es su encuadre desde el AD08). Pendiente de que
  Carol decida si se cambia.
- **Clips de otros robots (video 21):** no hace falta cortar los .mp4 (traen subtítulos). `src/abogado/bare.ts` vuelve a pintar las escenas
  originales sin títulos ni subtítulos; mira `SEGS` en `src/cinco/clips.tsx` (rama del 21). En la nube, saca los cuadros de prueba de a una tanda.

## Notas del 21-dic-2026 (robots 19 y 20, AD13)

- Ejecución sin acceso al PC: código de los robots 19 (`src/pension/`) y 20 (`src/lealtad/`) en sus ramas (la del 20 sale de la del 19) y AD13 ya
  estaba en `videos/aldia`. Render pendiente en el PC.
- `wf()` busca por el **inicio** de la palabra: «contra» también encuentra «contratos». Revisa que cada palabra clave sea única en su escena
  (o usa el tercer argumento, `wf(2, "contra", 2)`), en `story.ts` y en `scoreNN.py`.
- Tiempos estimados sin voz: crea mp3 en silencio de la duración de cada escena (ffmpeg `anullsrc`) para correr `assemble.py` y `subs.py`; bórralos después.

## Notas del 25-dic-2026 (robots 22 y 23)

- Código de los robots 22 (`src/cuota/`, CuotaShort) y 23 (`src/vitalicia/`, VitaliciaShort) en sus ramas (la del 23 sale de la del 22, que sale
  de la del 20). Se copió el 20 (`src/lealtad/`) cambiando hologramas, palabras clave (`K`), títulos y `score`. Render pendiente: la pantalla del
  PC estaba bloqueada (el acceso al Explorador se aprobó, pero Windows rechaza los clics con la sesión bloqueada). `render-22.bat` y
  `render-23.bat` quedaron escritos en `videos\out`.
- El robot 24 (guion aprobado) queda para la próxima semana (tope de 2 por semana).
- Portada: elegir una palabra de la escena 1 cuando el holograma del gancho ya está completo (22: `palabra:pleito`, 23: `palabra:acab`).

## Notas del 29-dic-2026 (robots 25 y 26, AD14 y AD15)

- Ejecución sin acceso al PC (la tarea corrió en la nube sin la computadora): código en ramas y render pendiente. No se pudieron escribir .bat.
  Comando único de la semana para Git Bash: `herramientas/video/render-semana-2026-12-29.sh` (robots 22, 23, 25 y 26 desde la rama del 26, que
  trae a los otros; AD14 y AD15 desde `videos/aldia`; repite la unión).
- Robots de campaña (no son casos): 25 (`src/referidos/`, ReferidosShort) y 26 (`src/premios/`, PremiosShort), copiados del 23. La escena 6 no
  es el cierre de siempre, así que la interfaz de la app de las tomas 9-10 se cambió por un holograma propio (`drawPlazo`) y las claves `K` de la
  escena 6 apuntan a otras palabras. En el 25 se quitó el zumbido de «error» del score.
- Elegidos por fecha (campaña con registro hasta el 15-ene): 25 (lun 4-ene) y 26 (jue 7-ene). El robot 24 (15-ene) pasa a la próxima tanda.
- Estimador de tiempos sin voz (palabras por letras + pausas, mp3 en silencio) usado para cuadros de prueba: ~55 s; la voz real los reemplaza.

## Notas del 1-ene-2027

- Carol corrió el 29-dic el comando de la semana en su PC: robots 22, 23, 25, 26 y AL DÍA 14 y 15 quedaron en `videos\out\listos` (todos a -14 LUFS).
  Esta sesión no tuvo que renderizar: los revisó, los subió a `animados/listos/` y los dejó como borradores en Metricool (18 publicaciones).
  Antes de renderizar, mira siempre si `out/listos/` ya tiene el video (por fecha) y si su `render-NN.estado` o `qaNN/report.md` es reciente.
- Short del 23 a las 7:00 p. m. del mié 13-ene: a las 6:00 p. m. va el Short de «Volvieron los juzgados».
- Próxima tanda (vie 8-ene): robots 24 (sale 15-ene) y 27 (19-ene), con guion aprobado.
