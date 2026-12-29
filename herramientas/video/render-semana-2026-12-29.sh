# Render de la semana (29-dic-2026), para pegar en Git Bash en el PC de Carol. ~6-10 min por video.
# La rama del robot 26 trae también el 22, el 23 y el 25 (salen una de otra). AL DÍA va en su rama.
cd ~/Justibot && (git stash || true) && git fetch
unir() {  # repite la unión imagen + sonido (el script a veces falla con "Bad address" y deja el video viejo)
  rm -f "out/$1_final.mp4" && ffmpeg -nostdin -y -v warning -i "out/$1_raw.mp4" -i "$2" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "out/$1_final.mp4" && cp "out/$1_final.mp4" "$3"
}
git checkout videos/short-26-y-el-premio-es-para && git pull && cd videos
bash producir-video.sh 25 && unir referidos audio25/mix.wav out/listos/justibot-25-que-gana-el-que-refiere.mp4
bash producir-video.sh 26 && unir premios audio26/mix.wav out/listos/justibot-26-y-el-premio-es-para.mp4
bash producir-video.sh 22 && unir cuota audio22/mix.wav out/listos/justibot-22-la-cuota-del-mes-no-espera.mp4
bash producir-video.sh 23 && unir vitalicia audio23/mix.wav out/listos/justibot-23-la-cuota-no-muere-con-quien-paga.mp4
cd ~/Justibot && git checkout -- . && git checkout videos/aldia && git pull && cd videos
bash producir-video.sh AD14 && unir aldia_AD14 voice-aldia/AD14/mix.wav out/listos/justibot-aldia-AD14.mp4
bash producir-video.sh AD15 && unir aldia_AD15 voice-aldia/AD15/mix.wav out/listos/justibot-aldia-AD15.mp4
echo "Listo. Escribe «videos listos» en la conversación del cerebro."
