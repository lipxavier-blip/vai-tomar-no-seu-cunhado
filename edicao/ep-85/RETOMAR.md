# Ep 85: onde parou (16/12/2026)

Episódio: 63:11 brutos, Felipe + Bruno, gravado 11/12; festa da firma do Bruno em São Paulo.
Faixas: `~/Podcasts/Vai Tomar no Seu Cunhado/Temporada 6/85/` (transcrição `bruno-felipe.txt`). `~/Downloads/85.mp3` = cópia local da voz do Bruno (bate com a faixa dele, 3,92 s atrasada), só reserva.
- Scripts copiados do ep-84; o topo do `edit.py` AINDA tem os tempos do 84, trocar tudo antes de renderizar.
- Bruto: Felipe -19,6 LUFS, Bruno -26,7.
- O áudio do Felipe cai no fim (última fala ~3640 s); o Bruno encerra sozinho e pede "Sobe o som, Rômulo!".
- 16/12: WAVs intermediários do ep-84 apagados com ok dele. stems.sh feito (fel_p/bru_p). denoise.sh, gaps.py e asr.py rodando em sequência; asr.log termina em ASR_DONE.

## Próximo
candidatos/ruídos → página do mapa.

## 16/12: mapa na página
- Vozes limpas, Whisper, candidatos ok. Ruídos (ruidos.log) e verificação dos finos (verifica.log) em background.
- Página do mapa: `aprovacao/aprovacao.html` (gen.py), porta 8820 → `decisoes.json`. Finos: `gen_finos.py` → `finos.html`, porta 8821 → `decisoes-finos.json` (depois do VERIF_DONE).
  Subir: `cd aprovacao && nohup python3 ../../servidor_aprovacao.py aprovacao.html decisoes.json 8820 &`
- Tempos: START 7.3; grito em sincronia, acaba 464.3 nas duas → INTRO_SPLIT ~464.35, PROTEGE 458–466 (mudos.py ainda tem o do 84); END 3784, música sobe depois do "Sobe o som, Rômulo" (~3783.5).
- Blocos: 467 · 792 · 1149 · 1703 · 1891 · 2686 · 3204.

- Finos na página (porta 8821 → aprovacao/decisoes-finos.json, ordem em finos_ordem.json). fel_m/bru_m e gaps_m.npy prontos, com PROTEGE do grito e devolução dos mudos colados em fala. Próximo: ler decisoes.json + decisoes-finos.json → topo do edit.py → avisar → render FAIXA=m.

- 16/12 14:19: finos salvos (6 cortam, 5 ficam; bordas dele em decisoes-finos.json). FALTA o mapa (decisoes.json) pra montar o corte 1.

- 16/12 14:26: mapa salvo (decisoes.json). Início 0:01,6; corta bastidor 0:14–1:05, "tô gritando" e o mudo; reverb no Bruno até "Esquece, Rômulo" (reverb.py → fel_r/bru_r, render FAIXA=r); grilo; alertas full remoto e roommate. Recusou Pizzicato Flow e Fun Time neste episódio.
- Trilhas novas na página `aprovacao/trilhas.html`, porta 8822 → decisoes-trilhas.json. Depois: trocar BEDS no edit.py (empresa 792, esquenta 1149.4, karaokê 2686) e renderizar `EP=85 V=1 FAIXA=r nice -n 19 bash master.sh`.

## 16/12 à tarde: render do corte 1 interrompido (Mac sem memória, travando)
- Trilhas decididas (decisoes-trilhas.json) e já no edit.py: Diner na empresa e no sábado, Funky Jazz Cocktail Bar no esquenta e no karaokê, Cozy no resto. voice_lim.wav pronto; nenhum mp3 gerado.
- O edit.py carrega o episódio inteiro na memória. ANTES de rodar de novo: fazer a montagem em pedaços (memmap / float32, sem SO_MUSICA junto). Só rodar com o ok dele.
- Depois: `EP=85 V=1 FAIXA=r nice -n 19 bash master.sh` → medir_trilhas.py → previas.py → página das prévias.

## 16/12 ~15h30: corte 1 renderizado, prévias esperando ele
- `render_leve.sh` (EP=85 V=1; pico 180 MB, trava de 700 MB) no lugar do master.sh; o edit.py agora trabalha em pedaços. Precisa do voice_lim.wav (amix de fel_r/bru_r, 1ª linha do master.sh).
- Corte 1: 60:43, -16,0 LUFS, -2,4 dBTP, todas as trilhas 27,7 dB abaixo da fala. Emendas conferidas por transcrição.
- Página das prévias: aprovacao/previas1.html (gen_p1.py), porta 8823 → decisoes-p1.json. Depois: ele ouve inteiro → título/descrição → creditos-ep-85.md.
- Prévias do corte 1: 8 aprovadas; 2 ajustes feitos (corte do bastidor agora 13,7–52,75; notificação do WhatsApp em 3752,6). Render de teste `teste_c1b.mp3` (60:58). Página aprovacao/previas1b.html, porta 8824 → decisoes-p1b.json. Aprovado → mover o teste por cima do corte 1 (mesmo número, ele ainda não ouviu inteiro) e página do episódio inteiro.
- Notificação em Efeitos/: som do app WhatsApp (Meta), sem licença: pôr em creditos-ep-85.md.

## 16/12 ~15h50: prévias aprovadas, corte 1 final (60:58) esperando ele ouvir inteiro
- Página aprovacao/corte1.html, porta 8825 → decisoes-c1.json (minuto do corte → Riverside por mapa_c1.json).
- Depois de aprovado: título e descrição (página, curta), creditos-ep-85.md, transcrição pra transcricoes/85-slug/, commit, /publicar-episodio-vtnsc.

- Ele vai ouvir o corte inteiro depois. Título e descrição: descricao-ep-85.html (raiz do repo), porta 8826 → descricao-ep-85-aprovada.json. Capa: ele disse que NÃO é comigo ("Capa não"). Créditos em creditos-ep-85.md.

- 16/12 15:53: título "Festa da firma" e descrição aprovados (descricao-ep-85.md); músicas sobem assim. Transcrição em transcricoes/85-festa-da-firma/. FALTA: ele ouvir o corte 1 inteiro (porta 8825) e a capa chegar na pasta 85. Push só quando o episódio estiver subindo.

- 16/12 16:14: começo refeito, opção A (corte 13,7–75,12) já no edit.py, SEM render. Ele está ouvindo o corte 1 (60:58) na porta 8825; os minutos dele convertem por mapa_c1.json (do corte 1, não regravar). Quando salvar decisoes-c1.json: aplicar tudo e renderizar o corte 2 (`EP=85 V=2 bash render_leve.sh`).

- 16/12: ele ouviu e disse "Aprovado" no chat. Gerando o corte 2 = corte 1 + começo novo (opção A), sem outros ajustes.

- 16/12: **CORTE 2 É O FINAL** (60:36, -16,0 LUFS, -2,6 dBTP): `Episódio 85 - corte 2 (normalizado).mp3`. Igual ao corte 1 aprovado, só com o começo da opção A. Falta a capa; depois /publicar-episodio-vtnsc. Corte 1 e prévias 1 e 2 só saem do disco com o ok dele.

- Corte 1 e prévias na Lixeira (ok dele, 16/12). Título e descrição passados pra ele mandar pra Paula fazer a capa.

## 18/12: publicação
- Capas chegaram e conferidas. Spreaker RASCUNHO 77133321 (T6 ep 85, 8 tags, descrição e 📬 ok no GET). Token do YouTube vale (testado 18/12).
- Audiograma renderizando em ~/Podcasts/.../Audiogramas/Episódio 85 - Festa da firma.mp4. Depois: upload privado (descricao-youtube-85.txt na pasta 85), thumbnail, commit + push, ficha do Obsidian.
- Ficha da wiki já escrita, sem commit. legenda-instagram-85.txt na pasta 85.
- 18/12 ~12h30: YouTube PRIVADO OpgbHCZs6z8. Ficha do Obsidian criada. Falta: ele publicar nos dois, Instagram pelo celular; depois conferir por API e concluir no Task X (notas → 86).
- 18/12: NO AR nos três (Spreaker, YouTube, Instagram). Task X → 86. Ep 85 fechado.
