# Centro de mando JustiBot

- **Página real:** https://claude.ai/artifact/NwSo9EKAAJEQm9ZyRW6SFH (slug `b1a9f8f6-8e9e-40ed-a44b-9af900b23258`)
- Maqueta aprobada: https://claude.ai/artifact/2jzSk8sq9i86jkN7iyHcAY
- Reemplaza al tablero viejo (https://claude.ai/artifact/L82r9TG3Lbd3yghzpQaH2C), que ya no se actualiza.
- Código fuente de la página: `herramientas/centro-de-mando/index.html` (se publica con publish_files sobre el mismo slug).

## Qué lee en vivo

- **Metricool** (con la cuenta de Carol): indicadores del periodo y del anterior, vistas por día y por red,
  publicaciones de la semana. TikTok: vistas por video (TKPO02 fecha, TKPO05 texto, TKPO07 vistas).
- **Registros y pagos:** pendiente de conectar Google Analytics (GA4 G-PJ9LZYFDRN).

## Base de datos del artefacto (lo que escriben los agentes)

Herramientas: `db_list`, `db_get`, `db_write` (con `ifVersion` en documentos que ya existen) y `upload_asset`
para vistas previas (JPG 540×960 o MP4 liviano `ffmpeg -vf scale=540:-2 -crf 28`; el archivo debe estar bajo /home/claude).

| Colección / documento | Campos | Quién escribe |
|---|---|---|
| `piezas/<id>` | `titulo`, `formato`, `redes`, `estado`, `fecha` (AAAA-MM-DD), `hora` ("6:30 p. m."), `uuids` (Metricool), `caption`, `preview {kind: "image"\|"video", src: "/_blob/<id>", poster}`, `archivo`, `aprobado`, `cambio`, `resultados` | Guionista, diseñador, productor, community manager. Carol: `aprobado`, `cambio` |
| `ideas/<AAAA-MM-DD>-<n>` | `titulo`, `formato`, `gancho`, `porque`, `fuentes`, `alcance` (A/M/B), `conversion`, `semana`, `orden`, `estado` (propuesta / elegida / descartada) | Investigador. Carol elige |
| `agentes/<id>` | `estado` (Listo / Trabajando / Te necesita / En espera / Error), `ahora`, `ultima` | Cada agente al terminar. ids: investigador, guionista, productor-video, disenador, community-manager, analista |
| `aprendizajes/<id>` | `orden`, `titulo`, `texto` (con el número y la fuente, y el próximo paso) | Analista |
| `plan/actual` | `mes`, `titulo`, `meta`, `texto`, `estado` (por aprobar / aprobado), `cambio` | Analista. Carol aprueba |
| `pedidos/<id>` | `texto`, `estado` (pendiente / hecho), `creado`, `respuesta` | Carol pide; el agente que lo atiende marca `hecho` y responde en una línea |

## Estados de una pieza

`idea elegida` → `guion por aprobar` → `guion aprobado` → `en producción` → `diseñada` / `listo para programar`
→ `por aprobar` (ya en Metricool como borrador) → `aprobado` → `programado` → `publicado`.

- "Aprobar" en la página: si la pieza tiene borradores en Metricool, los programa en ese momento
  (`updateScheduledPost` con `draft: false`) y deja `estado: "programado"`. Si Metricool falla, deja `aprobado: true`,
  `estado: "aprobado"` y `errorProgramar`: el community manager la programa en su revisión diaria.
- "Pedir cambio" guarda `cambio` y pone `aprobado: false`. El agente responsable lo atiende, borra `cambio`
  (`{"__delete__": true}`) y vuelve a dejar la pieza `por aprobar`.

## Falla conocida (23-nov-2026)

Al aprobar en el panel, solo se programa la publicación de Instagram + TikTok. Las de Facebook y YouTube quedan en
borrador y la pieza marca `errorProgramar` («Metricool respondió con un error»): el panel manda `instagramData` en
publicaciones que no llevan Instagram y Metricool lo rechaza. Mientras se corrige, la revisión diaria (8:43 a. m.)
debe revisar en Metricool **todos** los uuids de cada pieza aprobada y pasar a `draft: false` los que sigan en borrador.

**16-dic-2026:** se corrigió en la página (`infoFrom` ya solo manda los datos de las redes de cada publicación). Confirmado el mismo día:
Vacaciones y Sin novedad ep. 4 quedaron programadas en todas las redes al aprobar. El Traductor ep. 3 falló en las 4, quizá porque la página
tenía cargados los datos de antes de cambiar los borradores (Metricool cambia el `id` en cada edición). La revisión diaria sigue comprobando todos los uuids.

## Piezas diseñadas: que Carol pueda aprobarlas

El `aprobado: true` del guion no vale para el diseño. El botón «Aprobar» solo sale con `estado: "por aprobar"`: al terminar un diseño hay que
crear los borradores en Metricool y dejar la pieza en `aprobado: false`, `estado: "por aprobar"` y con sus `uuids`. Una pieza «diseñada» no tiene botón.

**18-dic-2026, corregido:** la página pedía 6 semanas de Metricool de una vez; con muchas publicaciones Metricool responde «exceeds the maximum allowed size», la lista quedaba
vacía y al aprobar la pieza pasaba a `aprobado` sin programarse ni avisar. Ahora lee por tramos de 5 días, busca los borradores de la pieza en el momento de aprobar, los programa y
comprueba que ninguno siga en borrador. Si algo falla, lo dice, guarda `errorProgramar` y deja el botón «Programar» en las piezas `aprobado`. Las tarjetas por aprobar o por programar muestran la `nota`.
Las sesiones también deben leer Metricool por tramos cortos (máximo una semana).
