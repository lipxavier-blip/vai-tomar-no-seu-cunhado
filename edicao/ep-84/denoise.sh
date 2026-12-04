set -e
# ep 84: pisos medidos depois do EQ (Felipe -65, Bruno -78). Headset novo do Bruno (FIFINE) já cancela ruído e não tem apito:
# sem notch (os tons de 2/4/6 kHz do 83 não aparecem no espectro dos trechos calados)
ffmpeg -v error -y -i fel_p.wav -af "afftdn=nr=12:nf=-65:tn=1,agate=threshold=0.0056:ratio=2:range=0.25:attack=5:release=250:knee=4" -c:a pcm_f32le fel_d.wav
ffmpeg -v error -y -i bru_p.wav -af "afftdn=nr=12:nf=-78:tn=1,agate=threshold=0.0040:ratio=2:range=0.25:attack=5:release=250:knee=4" -c:a pcm_f32le bru_d.wav
echo DENOISE_DONE
