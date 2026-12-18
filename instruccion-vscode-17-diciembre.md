# Para pegar en Claude de VS Code (repositorio Justibot)

El 17 de diciembre (Día de la Rama Judicial) no debe contarse como día hábil en los términos judiciales de días: los despachos no atienden
(CGP, art. 118: no corren los días en que el juzgado está cerrado). No es festivo nacional. Haz esto en una rama nueva, sin tocar `main`, y muéstrame los cambios antes de unirlos:

1. Busca la calculadora de términos y cualquier otra función que cuente días hábiles (por ejemplo «Tu día», avisos y correos). Dime si hoy cuenta el 17 de diciembre.
2. Si lo cuenta, exclúyelo **todos los años** en los términos judiciales de días, como día inhábil judicial aparte de los festivos nacionales. No cambies los términos
   en meses o años ni los que no son judiciales. Si la calculadora muestra el detalle, que diga: «17 de diciembre: Día de la Rama Judicial, los despachos no atienden».
3. Agrega pruebas (notificación por estado, el término corre desde el día siguiente; vacancia 20-dic a 10-ene y festivo el 11-ene-2027):
   - 3 días: notificado 14-dic-2026 → 18-dic-2026 · 15-dic → 12-ene-2027 · 16-dic → 13-ene-2027 · 18-dic → 14-ene-2027
   - 5 días: 16-dic-2026 → 15-ene-2027
   - 10 días: 15-dic-2026 → 21-ene-2027
4. En la página `/vacancia-judicial/`, el ejemplo (notificado el martes 15 de diciembre de 2026, 10 días hábiles) dice «miércoles 20 de enero de 2027». Debe decir
   «jueves 21 de enero de 2027». Agrega una línea: «El 17 de diciembre, Día de la Rama Judicial, los despachos no atienden y no se cuenta en los términos de días.
   Si tu despacho no tiene vacaciones colectivas, confirma si atiende ese día». Revisa también los datos estructurados (FAQ) y otras páginas del blog con cuentas de diciembre.
5. Dime si hay usuarios con términos ya calculados que pasen por el 17 de diciembre de 2026, para decidir si se recalculan y se les avisa. No les escribas.
