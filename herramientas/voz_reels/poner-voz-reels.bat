@echo off
chcp 65001 >nul
set "LOG=%~dp0poner-voz-reels.log"
echo Poniendo la voz de Gonzalo a los reels de JustiBot... - tarda 2 o 3 minutos
"C:\Program Files\Git\bin\bash.exe" -lc "cd ~ && ( [ -d justibot-contenido ] || git clone https://github.com/yesser352-hub/justibot-contenido.git ) && cd justibot-contenido && git pull --ff-only && bash herramientas/voz_reels/poner-voz.sh semana_2026-12-26 semana_2026-12-29" > "%LOG%" 2>&1
findstr /C:"ESTADO: LISTO" "%LOG%" >nul && (echo. & echo LISTO: los reels con voz ya estan en GitHub. Avisale a Claude.) || (echo. & echo ALGO FALLO. Mira el archivo poner-voz-reels.log, que esta junto a este archivo, y mandaselo a Claude.)
pause
