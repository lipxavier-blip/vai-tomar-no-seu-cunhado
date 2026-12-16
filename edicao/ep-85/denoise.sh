set -e
# ep 85: pisos medidos depois do EQ, sem os zeros digitais (Felipe -72, Bruno -74); sem apito em nenhuma das duas, sem notch
ffmpeg -v error -y -i fel_p.wav -af "afftdn=nr=12:nf=-72:tn=1,agate=threshold=0.0045:ratio=2:range=0.25:attack=5:release=250:knee=4" -c:a pcm_f32le fel_d.wav
ffmpeg -v error -y -i bru_p.wav -af "afftdn=nr=12:nf=-74:tn=1,agate=threshold=0.0040:ratio=2:range=0.25:attack=5:release=250:knee=4" -c:a pcm_f32le bru_d.wav
echo DENOISE_DONE
