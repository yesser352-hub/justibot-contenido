# Marca JustiBot: reglas para todo el contenido

Fuentes: sistema de diseño JustiBot (https://claude.ai/artifact/87wA1B8wvCk66KYrRmZwp8), estrategia de
contenido (https://claude.ai/artifact/BLsHp1mWeXRPufN5z6p1VW), plan SEO de 90 días
(https://claude.ai/artifact/Y4HU4ULq6XjXCf8SLHVH5E) y las decisiones de Carol. Si algo choca, manda Carol.

## Tono

- Sobrio, profesional y verificable. Que no parezca hecho con IA. Nunca prometer lo que JustiBot no hace.
- Le hablamos al abogado litigante, al estudiante, al judicante y al auxiliar jurídico colombiano.
- Trato: de **tú** al público en redes; **Dr./Dra.** y de usted en mensajes a embajadores; de usted con
  creadores que escriban así.
- El título promete algo concreto: un número, un precio, un error, un dato.
- Sí: el humor del día a día del litigio (estados, radicados de 23 dígitos, "al despacho", captchas, el Excel
  heredado). No: burlarse del dependiente o del auxiliar, miedo disciplinario explícito, tono de startup.
- Quemado, no usar: "perder una actuación / un término".
- Cada video o reel cierra con una pregunta que se pueda responder en cinco palabras (es lo que más comentarios trae).

## Palabras

| Evitar | Usar |
|---|---|
| automatiza, optimiza, solución, plataforma LegalTech, revoluciona, inteligente | revisar, el reporte, el parte |
| notificación, te notificamos | novedad, aviso, reporte (la notificación la hace el despacho) |
| tiempo real, 100 % confiable, todas las actuaciones | "cada día", con la hora real cuando se sepa |
| oficial, Centro de Operaciones Judiciales | herramienta privada de seguimiento |

## Visual

**Estilo vigente: EXPEDIENTE** (decisión de Carol del 30-nov-2026; los diseños de antes eran muy básicos). Va en TODOS los
carruseles, posts, portadas de reels de marca e historias. Código: `herramientas/estilo_expediente.py`
(`portada()`, `lamina()`, `concepto()`, `cierre()`, `historia()`, `shoot()`, `render_reel()`). Ejemplo: `herramientas/semana_2026-12-07.py`.

- **Escritorio:** fondo azul marino **#0a1525** con brillo azul arriba a la izquierda.
- **Hoja de papel** crema **#f6f1e4** girada -1,2°, franja azul **#3b82f6** arriba, renglones muy suaves y sombra fuerte. Texto en tinta #0a1525.
- **Títulos** Inter Display 900, grandes (84-110 px), con la frase clave resaltada en amarillo **#fde047** (subrayado grueso de marcador, no fondo completo).
- **Etiqueta superior** en IBM Plex Mono mayúsculas («EXPEDIENTE · SERIE» en la portada, «FOLIO N · TEMA» en las demás) y pie «FOLIO N DE M».
- **Palabra o sigla protagonista** enorme (≈200 px) en azul **#1d4ed8** en las láminas de concepto. **Notas adhesivas** amarillas giradas para datos curiosos o advertencias.
- **Sello rojo #dc2626** girado: «DESLIZA →» en la portada y «REVISADO ✓» u otro corto en el cierre. Nunca tapa texto ni el botón.
- **Clip** gris en la portada.
- **Cierre:** logo (en papel claro: `filter: invert(1) brightness(.2)`, mínimo 220 px de ancho), frase con resaltador y botón azul
  #1d4ed8 «Pruébalo gratis · www.justibot.com.co» en una sola línea, siempre con www. Puede llevar una captura pixelada de `herramientas/capturas/` pegada como hoja.
- **Sin emojis dentro de imágenes o videos** (en los textos de las publicaciones sí). Nada de stock sonriente ni imágenes generadas con IA.
- **Portada:** todo reel empieza con un fotograma con título, nunca fondo vacío (`render_reel()` ya lo hace).
- Formatos: post y carrusel 1080×1350; reels, portadas de reel e historias 1080×1920 con papel más alto y zona segura de 250 px arriba y abajo
  (historias: 400 px libres abajo para el sticker).
- En TikTok **todo lleva música**, carruseles incluidos (como video). Música de `musica/`, sin repetir seguidas.
- Los videos del robot y JUSTIBOT AL DÍA tienen su propio estilo (no cambian).

## Publicaciones

- Instagram y TikTok: "Pruébalo gratis 👉 enlace en el perfil". Facebook: "Pruébalo gratis 👉 https://www.justibot.com.co/".
- YouTube Shorts: título con #Shorts, etiquetas, "no es para niños".
- 4 a 8 hashtags: #abogadoscolombia #litigio #ramajudicial #derechocolombia #justibot + 1 o 2 del tema.
- Máximo 2 publicaciones al día, separadas varias horas. De lunes a domingo; fines de semana con piezas ligeras.
- **Mezcla de cada semana (aprobada por Carol el 16-dic-2026):** 2 videos del robot, 2 JUSTIBOT AL DÍA, 2 reels de marca con voz y 1 carrusel (o un
  post de una imagen si el tema no da para carrusel).
- Detalle de Metricool y formatos por red: `herramientas/GUIA.md`.

## Lo que nunca se dice

- Que JustiBot "solo te escribe cuando pasa algo": el reporte llega **todos los días, haya o no novedades**.
- Que envía el auto escaneado: envía la **fecha y la descripción** de cada actuación.
- Que el reporte se puede reenviar al cliente: no se puede, trae procesos de varios clientes.
- API, webhooks, cobros por radicado, "tiempo real", "oficial", "nunca más se te vence un término".
- Cupones o descuentos: no existen, salvo NAVIDAD10 dentro de esta campaña. Fuera de ella, el código de afiliado da comisión y el referido recibe 10 días gratis del plan Municipal.
  **Campaña de Navidad (pedido final de Carol, 17-dic-2026; tablero https://claude.ai/artifact/RnDiimUnrAuuQKcjEw1fCG):** registro con código del 20-dic al 15-ene-2027; prueba de
  cualquier plan, completo y con superintendencias, hasta el **31-ene** (cambio de Carol, 18-dic; antes 20-ene). También la activan Starter y vencidos con al menos 1 proceso (plazo: 15-ene). NAVIDAD10: 10 % en el primer mes, si paga hasta el 5-feb (confirmado por Carol, 18-dic). Sin cobro automático al terminar (Carol, 18-dic).
  Afiliado: 15 % cada mes mientras el referido pague. Premios para los 3 afiliados con más referidos que hayan pagado hasta el 11-feb (confirmado por Carol, 18-dic; en las piezas no se dice la fecha) (mínimo 1, sujetos a verificación): 1.º regalo físico + 1 mes;
  2.º regalo pequeño + 1 mes; 3.º 15 días. El regalo físico no se cuenta antes del 28-dic. Si no paga, vuelve a Starter sin perder procesos.
  No se publica hasta que Carol confirme que el código ya está en línea.
- Fiscalía y Policía: no destacarlos solos hasta aclarar qué se consulta y con qué alcance.

## Datos confirmados del producto

- Consulta fuentes oficiales: Rama Judicial, SAMAI (Consejo de Estado), SIUGJ, SIC, Supersociedades,
  Supersalud, Superfinanciera, Contraloría, Fiscalía y Policía. Compara con la consulta anterior y detecta cambios.
- Reporte por correo todos los días. Calculadora de términos en días hábiles con festivos y vacancia,
  pantalla "Tu día", importar procesos desde Excel, filtros y etiquetas.
- No cobra por radicado. Precios mensuales («al mes», confirmado por Carol el 7-dic-2026). Planes: Starter (prueba de 90 días, confirmado por Carol el 23-dic-2026; antes decía 1 mes. 5 radicados), Municipal $19.900 (50), Circuito $39.900 (200),
  Distrito $64.900 (400), Tribunal. Complemento de superintendencias $29.900.
- Los procesos con reserva legal no se pueden vigilar.
- JustiBot lleva 2 años en el mercado; lo fundaron dos amigos (no abogados); el hermano de uno fue asistente jurídico.
- Si no se sabe si algo es cierto del producto: **preguntarle a Carol antes**, no suponer.

## Privacidad y casos reales

- Nunca datos reales de clientes (radicados, partes, juzgados): capturas pixeladas (`herramientas/capturas/`) o ejemplos claramente ficticios.
- Casos de las cortes: no nombrar a menores ni a víctimas; personas como siluetas abstractas.
- Distinguir quién decidió qué (juzgado, tribunal, corte). No presentar un caso como regla automática.
  Suspensión no es anulación; tutela no es juicio penal.

## JUSTIBOT AL DÍA (noticiero)

- «JUSTIBOT AL DÍA. Historias reales. Debates sin filtros.» Noticiero animado vertical 9:16 de 45 a 90 s, **2 episodios por semana**.
- Presentan **Carol Rodríguez** (voz es-CO-SalomeNeural) y **Yesser Palacios** (voz es-CO-GonzaloNeural); el robot JustiBot
  es el "analista jurídico" (Gonzalo con tono más agudo) y explica la norma con el artículo exacto.
- Solo noticias judiciales de Colombia de los **últimos 15 días**, cada dato con **2 fuentes**.
- **Etapa procesal exacta, siempre dicha y en pantalla:** investigado (indagación/investigación), imputado, acusado (o
  llamado a juicio), condenado (decir si en primera instancia, segunda o en firme), absuelto. Nunca llamar
  "culpable" o "delincuente" a quien no está condenado en firme. Decir en voz alta "se presume inocente" cuando aplique.
- Contar también la versión de la defensa o del procesado si existe. Neutral en política: el debate es jurídico, no partidista.
- Nada de víctimas de delitos sexuales, menores ni familiares identificables: si el caso depende de eso, no va.
- Siempre termina con una pregunta jurídica a los abogados, fácil de responder en comentarios.
- Sin CTA de venta en la voz: el cierre gráfico ya pone el logo y "Pruébalo gratis · www.justibot.com.co".

## Redes y cuentas

Instagram justibot.notifier · TikTok justibot_oficial · Facebook página 1229850563547585 ·
YouTube canal UCbw1mUd6ZSShYTGXsbCSj1g · Metricool marca "justibot.notifier", blogId 6544004, America/Bogota ·
Web https://www.justibot.com.co/ · Soporte soporte@justibot.com.co.

## Horario de mensajes comerciales (Ley 2300 de 2023, arts. 3 y 5)

- Correos, WhatsApp y SMS comerciales: lunes a viernes 7 a. m. a 7 p. m., sábados 8 a. m. a 3 p. m. **Nunca domingos ni festivos.** Máximo un contacto al día. Solo a quien aceptó recibirlos.
  Fuente: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=213990 (leída el 18-dic-2026; confirmar el alcance con la abogada que revisa las bases).
