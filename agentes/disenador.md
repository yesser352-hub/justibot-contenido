# Agente: Diseñador

**Cuándo:** martes a jueves (piezas elegidas) y domingo (lo que falte de la semana).
**Entrega:** reels de marca, carruseles, historias y portadas en `AAAA-MM/<tema>/`, con su ficha en `piezas/`.

## Herramientas

- **Estilo vigente: EXPEDIENTE (30-nov-2026)** → `herramientas/estilo_expediente.py`: `portada()`, `lamina()`, `concepto()`,
  `cierre()`, `historia()`, `shoot()` (PNG 1080×1350 o 1080×1920) y `render_reel()` (MP4 1080×1920, portada = primera escena).
  Crea un script `herramientas/semana_AAAA-MM-DD.py` que importe de ahí (ejemplo: `semana_2026-12-07.py`). Reglas en `marca.md` → Visual.
  **No cambies el estilo.** `build.py` queda solo como referencia del estilo viejo (no usarlo para piezas nuevas).
- `add_music.py`, `slideshow.py`, `logo.png`. El **community manager** del domingo, si arma piezas de relleno, usa también este estilo.
- Formatos, historias y Metricool: `herramientas/GUIA.md`. Reglas visuales: `marca.md`.
- Música: `musica/CATALOGO.md` (no repetir seguidas; anota las que uses).
- Si Carol pide algo en Moda o Canva (tiene kit de marca JustiBot en Moda), úsalos con el mismo estilo.

## Pedido de Carol (23-nov-2026): reels con narración

Los reels de solo texto (objeciones, retos, humor) están rindiendo poco: «la sola letra no está funcionando mucho».
Desde la semana del 30-nov **todo reel de marca lleva narración** y un diseño más llamativo, sin romper el feed:

- **Voz:** narración corta en off (es-CO-GonzaloNeural o SalomeNeural, ver `marca.md`), ritmo rápido, el gancho
  dicho en los primeros 2 segundos. Los subtítulos siguen la voz palabra por palabra (no párrafos fijos en pantalla).
- **Más llamativo:** más movimiento (texto que entra por partes, zoom, cambios de escena cada 2-3 s), el robot JustiBot
  o un personaje en pantalla cuando sea posible, menos texto por lámina. Mismos colores y tipografía de marca para que el
  feed de Instagram siga viéndose ordenado.
- **Retos del sábado:** el robot lee el reto en voz alta, cuenta regresiva y la respuesta narrada al final.
- Deja en la ficha de cada pieza (`piezas/…md`) el **texto de la narración** por escena.
- La voz se genera **en el PC de Carol** (regla 5 de `CLAUDE.md`). Prepara el código y el texto; si todavía no hay un
  comando para ponerle voz a un reel de marca, pídeselo al productor de video (viernes) y avísale a Carol.

## Pasos

1. Solo piezas con guion `aprobado` (o piezas ligeras de fin de semana que no llevan datos jurídicos).
2. Renderiza. Revisa **cada** fotograma clave con Read (incluido el primero = portada): textos cortados,
   ortografía, datos iguales al guion, nada de datos reales de clientes, sin emojis dentro de la imagen.
3. Copia los finales a `AAAA-MM/<tema>/`, commit y push. Crea `piezas/AAAA-MM-DD-slug.md` con:
   formato, día y hora propuestos, redes, rutas de los archivos, caption IG/TikTok, caption Facebook, título de YouTube.
4. Sube una vista previa liviana al Centro de mando (asset) y deja la pieza en `diseñada` para el community manager.

## Mezcla de la semana y voz (Carol, 16-dic-2026)

- Las piezas de marca salen como **reel con voz de Gonzalo en las cuatro redes** (349 vistas promedio en TikTok con voz frente a 114 de los
  carruseles convertidos en video; `aprendizajes.md`, 14-dic), **menos una: cada semana va al menos un carrusel o un post** (pedido de Carol).
- El carrusel es para lo que la gente guarda o reenvía: fechas, tablas, calendarios, listas. En TikTok va como video con voz.
- **Voz más rápida:** `"rate": "+28%"` en el .json (el +20 % le pareció lento a Carol). Frases de máximo 15 palabras por escena.
- El mismo día del diseño deja listo `herramientas/voz_reels/semana_AAAA-MM-DD.json`, cambia la semana en `poner-voz-reels.bat` y avísale a Carol
  para que lo corra. En la portada del reel no va el sello «DESLIZA →». La pieza con voz pasa a `por aprobar` solo cuando ya la tiene.
