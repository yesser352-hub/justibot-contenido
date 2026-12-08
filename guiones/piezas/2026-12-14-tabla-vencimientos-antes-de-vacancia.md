# Carrusel — «Te notifican entre el 14 y el 18 de diciembre: ¿cuándo vence?»

Formato: carrusel 1080×1350, 7 láminas, estilo Expediente (IG y FB) + video con música para TikTok. Estado: por aprobar.
Idea de origen: `ideas/2026-12-07.md` #7. Publicación propuesta: **lunes 14-dic, 6:30 p. m.** (el mismo día arranca la última semana hábil).
Complementa el Reto #3 (sábado 12-dic, solo el caso del miércoles 16): aquí va la tabla completa de la semana.

## Datos verificados y fuentes

- **Regla:** el término de días empieza a correr **al día siguiente** de la notificación; en términos de días no se cuentan los de vacancia ni
  aquellos en que el despacho esté cerrado (CGP, art. 118). Fuentes: las mismas del Reto #2 y #3
  (`guiones/piezas/2026-12-12-reto-cuando-vence-vacancia.md`): texto oficial de la Ley 1564 de 2012 y leyes.co.
- **Supuesto:** notificación por estado; el término corre desde el día siguiente (mismo supuesto de los retos #2 y #3).
- **Vacancia:** del **20-dic al 10-ene** (Ley 270 de 1996, art. 146; anuncio del Consejo Superior para 2025-2026 con el mismo calendario fijo).
  **Viernes 18-dic**, último día hábil. **Lunes 11-ene-2027:** festivo de Reyes (el 6-ene-2027 es miércoles; Ley 51 de 1983). Despachos vuelven el
  **martes 12-ene**. (`planes/2026-12.md` y Reto #3)
- **Calendario:** 14-dic lunes … 18-dic viernes; 12-ene martes, 13 miércoles, 14 jueves (comprobado con calendario de Python).

**La tabla (término de 3 días hábiles, CGP):**

| Notificado por estado | Día 1 | Día 2 | Día 3 = vence |
|---|---|---|---|
| Lunes 14-dic | mar 15 | mié 16 | **jueves 17-dic** |
| Martes 15-dic | mié 16 | jue 17 | **viernes 18-dic** |
| Miércoles 16-dic | jue 17 | vie 18 | **martes 12-ene** |
| Jueves 17-dic | vie 18 | mar 12-ene | **miércoles 13-ene** |
| Viernes 18-dic | mar 12-ene | mié 13-ene | **jueves 14-ene** |

## Gancho elegido (y 2 alternativas)

- **Elegido:** «Notificado el miércoles 16. Vence… el 12 de enero.»
- Alt. 1: «Te notifican la última semana del año. ¿Vence antes o después de la vacancia?»
- Alt. 2: «3 días de término. 5 fechas distintas. Guárdalo.»

## Láminas (texto exacto en pantalla)

1. Portada. Etiqueta «EXPEDIENTE · VACANCIA» · «Te notifican entre el 14 y el 18 de diciembre. **¿Cuándo vence?**» · sello «DESLIZA →».
2. «FOLIO 2 · LA REGLA» · «El término corre **desde el día siguiente** a la notificación. Vacancia y festivos **no cuentan**.» · pie «CGP, art. 118».
3. «FOLIO 3 · EL CALENDARIO» · «Viernes 18: último día hábil · 20-dic a 10-ene: **vacancia** · Lunes 11-ene: festivo · Martes 12-ene: vuelven los despachos.»
4. «FOLIO 4 · ANTES DE LA VACANCIA» · «Lunes 14 → vence **jueves 17** · Martes 15 → vence **viernes 18**.»
5. «FOLIO 5 · LA VACANCIA EN EL MEDIO» · «Miércoles 16 → vence **martes 12 de enero** · Jueves 17 → **miércoles 13** · Viernes 18 → **jueves 14**.»
   Nota adhesiva: «El 16, el 17 y el 18 se notifica igual… pero vence en enero.»
6. «FOLIO 6 · OJO» · «Ejemplo con un término de **3 días hábiles** del CGP. Cada término depende de su norma (penal y tutela tienen reglas propias).»
7. Cierre: logo + «La calculadora de términos de JustiBot cuenta días hábiles **con festivos y vacancia**.» · «Guárdalo y mándaselo a tu colega.» ·
   «¿Te notifican esa semana? Sí o no.» · botón «Pruébalo gratis · www.justibot.com.co» · sello «REVISADO ✓».

## Captions

- Instagram/TikTok: ¿Te notifican por estado entre el 14 y el 18 de diciembre? Con un término de 3 días hábiles (CGP): lunes 14 → vence jueves 17 · martes 15 → viernes 18 · miércoles 16 → martes 12 de enero · jueves 17 → miércoles 13 de enero · viernes 18 → jueves 14 de enero. La vacancia va del 20 de diciembre al 10 de enero y el lunes 11 es festivo. Ojo: cada término depende de su norma. Guárdalo y mándaselo a tu colega. ¿Te notifican esa semana? Sí o no 👇 Pruébalo gratis 👉 enlace en el perfil #abogadoscolombia #litigio #ramajudicial #derechocolombia #justibot #vacanciajudicial #terminos
- Facebook: igual, con «Pruébalo gratis 👉 https://www.justibot.com.co/» y la página https://www.justibot.com.co/vacancia-judicial/
- YouTube Short (si el diseñador hace la versión vertical): «¿Cuándo vence un término de 3 días si te notifican del 14 al 18 de diciembre? #Shorts»

## Lista de verificación

- [x] Regla (CGP 118), vacancia (Ley 270 art. 146 + Consejo Superior), festivo de Reyes (Ley 51 de 1983 + plan) con 2 fuentes, las mismas ya verificadas en los retos.
- [x] Tabla recalculada día por día (sábados, domingos, vacancia y festivo excluidos). Coincide con la de la idea.
- [x] Matiz: «Cada término depende de su norma».
- [x] Solo funciones reales: calculadora de términos con festivos y vacancia. Sin datos de clientes.
- [x] Pregunta de sí o no y CTA por red. Tema relacionado con el Reto #3 pero en formato tabla (guardable).
