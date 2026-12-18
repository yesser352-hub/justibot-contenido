# Campaña «Navidad 2026»: cambio de fechas, prueba completa HOY y encendido automático

Soy Carol. Quiero probar hoy (viernes 18-dic-2026) la campaña de punta a punta, sin que la vean los usuarios, y que quede lista para encenderse sola el domingo 20. Haz las partes en este orden. Sigue la regla del proyecto: primero la migración, después el código. Este archivo reemplaza al anterior de los correos.

## Parte 1. Fechas nuevas (hora de Bogotá)

| Dato | Valor |
|---|---|
| Inicio para todos | 20-dic-2026, 12:00 a. m. |
| Registro con código y activación de la prueba | hasta el 15-ene-2027, 11:59 p. m. (antes 6-ene) |
| **Fin de la prueba gratis** | **31-ene-2027, 11:59 p. m.** (antes 20-ene) |
| NAVIDAD10 (10 % en el primer mes) | hasta el 5-feb-2027, 11:59 p. m. (antes 25-ene) |
| Pagos que cuentan para el ranking | hasta el 11-feb-2027, 11:59 p. m. (antes 31-ene) |

- Las dos últimas se corren porque, si la prueba termina el 31, casi nadie habrá pagado antes de esa fecha.
- Busca las fechas viejas en todo el proyecto (banner, página para elegir plan, panel de afiliados, texto de WhatsApp, «Premios y reglas del ranking», correos, administración y pruebas automáticas) y cámbialas. Ninguna pantalla de la campaña debe decir todavía «6 de enero», «20 de enero» ni «25 de enero».
- **Aviso pequeño en el registro:** revisa si la página de registro ya le dice a quien llega con el código de un afiliado que esa persona puede ganar algo. Si ya está, muéstrame el texto y no lo repitas. Si no está, agrega debajo del botón de registro, en letra pequeña pero legible: «Quien te invitó puede recibir un beneficio si contratas.» Solo aparece cuando hay código de afiliado.

## Parte 2. Modo de prueba, solo para mis cuentas

Necesito ver la campaña hoy como si ya hubiera empezado, pero solo en las cuentas que yo autorice:

1. En la campaña del admin, agrega «Modo de prueba» y una lista de correos autorizados. Para esos correos la campaña está activa desde ya. Para todos los demás, nada cambia hasta el 20-dic a las 12:00 a. m.
2. El registro de una cuenta nueva con mi código también debe funcionar en modo de prueba si su correo está en la lista. Antes de escribir el correo, la página no sabe quién es: dame un enlace privado para ver la franja azul y el registro sin que lo vea nadie más.
3. Para esas cuentas, una «fecha simulada» que me deje revisar qué pasa el 15-ene, el 25-ene, el 29-ene y el 1-feb, incluidos los correos de cada día. No cambies el reloj del servidor ni afectes a otros usuarios.
4. Todo lo que hagan esas cuentas queda marcado como prueba: no suma en ranking, premios, comisiones, «Activos (pago)» ni estadísticas.
5. **No se envía ningún correo a usuarios reales.** «Lanzar el correo único» en modo de prueba llega solo a la lista autorizada.
6. No hagas cobros reales. Para probar el pago usa el ambiente de pruebas de la pasarela; si no existe, simúlalo y dime qué parte no se pudo probar de verdad.

Si algo de esto no se puede hacer hoy sin arriesgar la producción, no lo fuerces: dime qué y propón la alternativa más segura (por ejemplo, una copia de pruebas con la misma base de código).

## Parte 3. Recorrido que vamos a probar

Primero córrelo tú con cuentas de prueba. Después dame los enlaces y datos para repetirlo yo en el celular y en el computador.

1. Entro con el enlace de un afiliado: veo la franja con los días que faltan y, debajo del botón de registro, el aviso pequeño. Sin código, el aviso no aparece.
2. Me registro y llego a «Prueba cualquier plan gratis».
3. Activo Tribunal: queda hasta el **31 de enero**, con superintendencias incluidas, y llega el correo de bienvenida.
4. Cargo un proceso: aparece en la cuenta y entra en el reporte diario.
5. Con una cuenta Starter o vencida que tenga procesos: veo «Activar mi prueba» y funciona.
6. Una cuenta sin código y sin procesos **no** recibe el beneficio.
7. Pido ser afiliado: quedo aprobado de inmediato, con mi código, el botón de WhatsApp y las reglas del ranking.
8. El afiliado ve a su referido. Cuando el referido paga (pago de prueba), se calcula el 15 %.
9. NAVIDAD10 descuenta 10 % solo en el primer mes.
10. Después del 15-ene (fecha simulada) ya no se puede registrar nadie con el beneficio.
11. El 1-feb (fecha simulada), quien no pagó vuelve a Starter y conserva sus procesos, sin ningún cobro automático. Quien pagó sigue en su plan.
12. Llegan los 6 correos, con la plantilla actual de JustiBot.

Entrégame una tabla con cada paso: funcionó, falló o no se pudo probar. Corrige lo que falle y vuelve a correr todo.

## Parte 4. Encendido automático

1. Cuando yo te escriba «aprobado», apaga el modo de prueba, borra o desactiva las cuentas de prueba y sus datos, y deja la campaña en «Activa» con inicio el **20-dic-2026 a las 12:00 a. m.**
2. Muéstrame la configuración final y confirma tres cosas: hoy y el sábado nadie la ve, el domingo se enciende sola aunque no haya nadie conectado, y cómo apagarla rápido si algo falla.
3. Deja listo, sin enviar, el correo único (correo 6). Lo lanzo yo el lunes 21.

## Parte 5. Textos de los correos

Reemplaza las plantillas de `templates/emails/campana/` con los textos de abajo.

- La primera línea de cada plantilla es el asunto. No cambies la redacción.
- **Diseño:** usa la misma plantilla base de los correos actuales de JustiBot (logo, colores, botones y pie de página). No hagas un diseño nuevo ni texto plano. Dime qué archivo base usaste.
- Cambia lo que está entre corchetes por las variables y enlaces reales. Si no hay nombre, usa «Buen día:» en vez de «Dr./Dra. [NOMBRE]:».
- Lo que va entre ** va en negrilla. Los enlaces principales van como el botón de la plantilla.
- Los correos 3, 4 y 5 no le llegan a quien ya pagó.
- El correo 6 sale solo a quienes aceptaron promociones y conserva el enlace para dejar de recibirlas.
- Si falta o sobra alguno frente a tus disparadores, no inventes texto: dime cuál.

---

### Correo 1

- **Cuándo:** Al activar la prueba
- **A quién:** Quien activa la prueba de la campaña
- **Asunto:** Bienvenido a JustiBot: empiece por sus procesos

Dr./Dra. [NOMBRE]:

Bienvenido/a a JustiBot. Su prueba del plan [PLAN] va hasta el **31 de enero**, con todo incluido.

El primer paso es cargar sus procesos: puede agregarlos uno por uno o importar su Excel. Desde ahí le llega un reporte al correo todos los días, haya o no novedades.

Empiece aquí: [ENLACE AL PANEL]

Un detalle de la temporada: los juzgados vuelven de vacancia el martes 12 de enero. Hasta entonces es normal que muchos reportes lleguen sin novedad.

Si algo no le cuadra, escríbanos a soporte@justibot.com.co.

Un saludo,
El equipo de JustiBot

P. D.: ¿sabía que usted también puede ganar el 15 % recomendando JustiBot? Toque «Quiero ser afiliado» en su cuenta.

**Condición:** desde el 12-ene-2027 no incluyas el párrafo «Un detalle de la temporada…», porque los juzgados ya habrán vuelto.

---

### Correo 2

- **Cuándo:** 3 días después de que la persona carga su primer proceso
- **A quién:** Quien está en prueba y todavía no es afiliado
- **Asunto:** Ya recibió sus primeros reportes

Dr./Dra. [NOMBRE]:

Ya recibió sus primeros reportes de JustiBot. Si le están sirviendo, quizá también le sirvan a un colega.

Puede hacerse afiliado desde hoy, aunque esté en prueba: toque «Quiero ser afiliado» y comparta su código. Cuando un colega pague su plan, usted recibe el 15 % cada mes, mientras siga siendo cliente.

Si sus colegas se registran hasta el 15 de enero, también prueban cualquier plan gratis hasta el 31.

Un saludo,
El equipo de JustiBot

**Condición:** desde el 16-ene-2027 no incluyas el párrafo «Si sus colegas se registran hasta el 15 de enero…».

---

### Correo 3

- **Cuándo:** Lunes 25-ene-2027
- **A quién:** En prueba y sin haber pagado
- **Asunto:** Le quedan 6 días de prueba

Dr./Dra. [NOMBRE]:

A su prueba del plan [PLAN] le quedan 6 días: va hasta el domingo 31 de enero.

Los juzgados están atendiendo desde el 12 de enero, así que es buen momento para aprovecharla. Revise que todos sus procesos estén cargados: [ENLACE AL PANEL]

Si ya sabe que quiere seguir, puede activar su plan aquí: [ENLACE A PLANES]. Con el código **NAVIDAD10** tiene un 10 % de descuento en el primer mes.

Un saludo,
El equipo de JustiBot

---

### Correo 4

- **Cuándo:** Viernes 29-ene-2027
- **A quién:** En prueba y sin haber pagado
- **Asunto:** Le quedan 2 días de prueba

Dr./Dra. [NOMBRE]:

Su prueba del plan [PLAN] termina este domingo 31 de enero. Le avisamos con tiempo para que decida con calma.

Si quiere que su reporte siga igual, active su plan aquí: [ENLACE A PLANES]. Los precios van por plan, no por radicado, y con **NAVIDAD10** tiene un 10 % de descuento en el primer mes.

No hay cobros automáticos: si no contrata, su cuenta vuelve al plan Starter y no pierde sus procesos.

Si no sabe cuál plan le conviene, cuéntenos cuántos procesos lleva y le ayudamos a escoger: soporte@justibot.com.co

Un saludo,
El equipo de JustiBot

---

### Correo 5

- **Cuándo:** Lunes 1-feb-2027
- **A quién:** Terminó la prueba y no pagó
- **Asunto:** Su prueba terminó: 10 % en su primer mes

Dr./Dra. [NOMBRE]:

Gracias por probar JustiBot. Su prueba terminó ayer y su cuenta volvió al plan Starter. Sus procesos siguen guardados.

Si quiere retomar el plan [PLAN], hasta el **viernes 5 de febrero** tiene un **10 % de descuento en el primer mes** con el código **NAVIDAD10**: [ENLACE A PLANES]

Y si JustiBot no le sirvió, nos ayuda mucho saber por qué. Puede responder a este correo con una línea.

Un saludo,
El equipo de JustiBot

---

### Correo 6 (correo único)

- **Cuándo:** lunes 21-dic-2026, 10:00 a. m.; lo lanza Carol
- **A quién:** cuentas Starter o vencidas con al menos 1 proceso cargado
- **Asunto:** Este diciembre usted también puede probar cualquier plan

Dr./Dra. [NOMBRE]:

Usted ya tiene procesos cargados en JustiBot. Este diciembre puede probar **cualquier plan gratis hasta el 31 de enero de 2027**, con todo incluido, también las superintendencias.

La extendimos hasta esa fecha por la vacancia: los juzgados vuelven el martes 12 de enero, y así alcanza a ver casi tres semanas de reportes con los despachos abiertos.

Tiene hasta el **15 de enero** para activarla: entre a su cuenta y elija el plan: [ENLACE PARA ACTIVAR]

Si paga su plan hasta el 5 de febrero, tiene un 10 % de descuento en el primer mes con el código **NAVIDAD10**. Si decide no seguir, su cuenta vuelve a Starter y no pierde sus procesos.

**¿Y si lo comparte?** Toque «Quiero ser afiliado» en www.justibot.com.co: cuando un colega pague con su código, usted recibe el 15 % cada mes, mientras siga siendo cliente.

Si tiene alguna duda, responda a este correo o escríbanos a soporte@justibot.com.co.

Un saludo,
Carol Rodríguez
JustiBot

---

### Texto del botón «Compartir por WhatsApp»

Cambia [CÓDIGO] y la dirección por el enlace propio del afiliado:

Colega, yo reviso mis procesos con JustiBot: me llega un reporte al correo todos los días, haya o no novedades. Si te registras con mi código [CÓDIGO] hasta el 15 de enero, pruebas cualquier plan gratis hasta el 31 de enero: www.justibot.com.co
