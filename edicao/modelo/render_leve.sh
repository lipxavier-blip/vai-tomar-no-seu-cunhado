#!/bin/bash
# Render com pouca memória: segundo plano (taskpolicy -b), um processo por vez, trava de 700 MB por processo. Uso: EP=85 V=1 bash render_leve.sh (FAIXA=m por padrão; apagar voice_lim.wav se as faixas mudarem)
OUT=${OUT:-~/Podcasts/"Vai Tomar no Seu Cunhado/Temporada 6/${EP}/Episódio ${EP} - corte ${V} (normalizado).mp3"}; export EP V OUT
leve() {
  taskpolicy -b nice -n 19 "$@" & local p=$! m=0 r
  while kill -0 $p 2>/dev/null; do r=$(ps -o rss= -p $p | tr -d ' '); r=${r:-0}; [ "$r" -gt "$m" ] && m=$r
    if [ "$r" -gt 716800 ]; then kill $p; echo "TRAVA: $1 passou de 700 MB"; return 9; fi; sleep 1; done
  wait $p; local c=$?; echo "[$1 pico $((m/1024)) MB, saída $c]"; return $c
}
set -e
FAIXA=${FAIXA:-m}
[ -f voice_lim.wav ] || leve ffmpeg -v error -y -i fel_${FAIXA:-d}.wav -i bru_${FAIXA:-d}.wav -filter_complex "[0][1]amix=inputs=2:normalize=0,alimiter=limit=0.6:attack=3:release=80:level=false" -c:a pcm_f32le voice_lim.wav
leve python3 edit.py
leve ffmpeg -v error -y -threads 1 -i ep${EP}_premaster.wav -af "alimiter=limit=0.75:attack=2:release=60:level=false" -c:a pcm_f32le ep${EP}_lim.wav
leve ffmpeg -hide_banner -nostats -i ep${EP}_lim.wav -af ebur128 -f null - 2> lufs.txt
I=$(grep -E "^\s+I:" lufs.txt | tail -1 | awk '{print $2}'); G=$(python3 -c "print(-15.7-($I))"); echo "lim $I LUFS, ganho $G"
leve ffmpeg -v error -y -threads 1 -i ep${EP}_lim.wav -af "volume=${G}dB" -ar 44100 -c:a libmp3lame -b:a 192k -id3v2_version 3 -metadata title="Episódio ${EP}" "$OUT"
leve ffmpeg -hide_banner -nostats -i "$OUT" -af "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=summary" -f null - 2> final.txt
grep -E "Input Integrated|Input True Peak" final.txt
leve python3 medir_trilhas.py
cp mapa.json mapa_c${V}.json
leve python3 previas.py
rm -f mix.raw voice.raw
echo RENDER_OK
