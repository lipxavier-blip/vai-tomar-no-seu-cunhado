# Ep 84: onde parou (03/12/2026, tarde)

Episódio: 45:26 brutos, Felipe + Bruno; headset novo do Bruno (FIFINE) e react da retrospectiva do Spotify pra criadores.
Pasta das faixas: `~/Podcasts/Vai Tomar no Seu Cunhado/Temporada 6/84/` (transcrição do Riverside: `bruno-bruno-bruno-1.txt`; não veio a faixa mixada).

## Pronto, em disco
- Vozes: `fel_p/bru_p` (Bruno bruto -22,9 LUFS, Felipe -19,3 → Bruno +3,5 dB antes do compressor) e `fel_d/bru_d` (nf -65/-78; o headset do Bruno não tem apito, sem notch).
- Whisper: `words_fel.json`, `words_bru.json`. Candidatos 187 → 111 filtrados → 11 aceitos (`aceitos.json`); 10 na página (o "E…" do grito fica).
- Mudos: `mudos.json` → `fel_m/bru_m` (171 s / 107 s mudos), PROTEGE 399,5–407,4 (grito). Pausas finais em `gaps_m.npy` (131 acima de 0,9 s).
- Página: `aprovacao/aprovacao.html` (gerada por `aprovacao/gen.py`), porta 8810, salva em `aprovacao/decisoes.json`, localStorage `vtnsc-ep84`.
  Subir de novo: `cd aprovacao && nohup python3 ../../servidor_aprovacao.py aprovacao.html decisoes.json 8810 &` e `open http://127.0.0.1:8810/`.

## Tempos (Riverside, s)
- START 16.8 ("Pronto. Tudo bem com você, Bruno?"; opção 13.4, "Pronto, agora eu tô gravando" do Bruno). END ~2722.0 (Adiós do Bruno 2720.9; adeus do Felipe 2719.3).
- Grito: Felipe 400.0–406.35, Bruno 400.75–406.25 (em sincronia). INTRO_SPLIT 406.35.
- Dúvida: João chorando 157–187 (recomendo deixar).
- Palmas: fim do "só da gente" 1490.0 (Bruno fala logo depois, ~1490.5) → palmas abaixo da fala.
- Ba-dum-tss: fim do "capitão gancho" 2303.2 (Bruno fala "badum-tss" 2304.0). Não está na biblioteca: baixar do Pixabay só se ele marcar.
- Alertas (fim acústico): first 2095.45 · load 1030.0 · review ~221.5 · dislike ~1955.6 · react 900.2 e 943.3 (os três últimos só se ele marcar; conferir por transcrição truncada).
- Blocos: FIRST_BED Cozy · 430.9 Soul (comentário do Paulo Teixeira) · 477.4 Cozy (home office) · 890.3 Fun Time (retrospectiva) · 2245.0 Cozy (gancho, contatos, tchau). TCHAU_AT ~2719.3.

## Próximo
Ler `aprovacao/decisoes.json` → topo do `edit.py` (GAPS_FILE='gaps_m.npy', KEEP=[]; END_SONG=None) → `EP=84 V=1 FAIXA=m nice -n 19 bash master.sh` (avisar antes).

## 03/12 ~16h: corte 1 pronto, prévias na página
- Grito: ele sincronizou na timeline (aprovacao/grito.html, porta 8811 → decisoes-grito.json); grito.py → fel_g/bru_g; INTRO_SPLIT 406.72.
- Cortes finos: ele achou os meus estranhos e marcou na mão (aprovacao/finos.html, gen_finos.py, porta 8812 → decisoes-finos.json). 6 cortes no edit.py.
- Ba-dum-tss: Pixabay bloqueia curl; ele baixou pelo navegador → Efeitos/Ba Dum Tss - adhimahadi (Pixabay 8279).mp3. creditos-ep-84.md na raiz.
- Corte 1: `EP=84 V=1 FAIXA=g nice -n 19 bash master.sh` → 43:32, -16,0 LUFS, -2,1 dBTP; BED_BELOW 27.7 (trilhas 27,4–28,0 dB abaixo da fala).
- Prévias: Temporada 6/84/prévias corte 1/ e aprovacao/previas1.html, porta 8813 → decisoes-p1.json.

## 03/12 ~16h30: prévias aprovadas, corte 1 final esperando ele ouvir inteiro
- Rodadas de prévia: alerta -8 dB (ALERT_GAIN 0.4), sem os 60 ms por baixo; palmas logo depois do pedido (1486.3, sem pausa, -10 dB); frase do Bruno pedindo o badum cortada (2303.6–2308.3; bru_h.wav zera 2303.27–2303.6, fel_h = fel_g); 24 mudos colados em fala devolvidos (mudos_c1.json = versão antiga). Alerta do "load" saiu (pedido dele); fica só o "first" (2095.65).
- Render: `EP=84 V=1 FAIXA=h nice -n 19 bash master.sh` → 43:27, -16,0 LUFS, -1,6 dBTP. Mapa em mapa.json (cópia mapa_c1.json).
- Página do corte inteiro: aprovacao/corte1.html, porta 8816 → decisoes-c1.json (minuto do corte 1 → Riverside pelo mapping).
- Prévias antigas (antes do ajuste) apagadas com ok dele.

## 11/12 ~10h50: pausa pra reiniciar o Mac
- Corte 1 inteiro: ele ainda não ouviu. Página `aprovacao/corte1.html`, porta 8816 → `decisoes-c1.json` (ainda não existe).
  Subir: `cd edicao/ep-84/aprovacao && nohup python3 ../../servidor_aprovacao.py corte1.html decisoes-c1.json 8816 &`
- Título APROVADO: "A gente precisa de escassez". Músicas: sobe assim mesmo. Tags aprovadas (ver `descricao-ep-84-aprovada-v1.json`).
- Descrição: a v1 voltou com "Você sempre explica demais". A v2 curta está na página e espera o ok dele:
  "Saiu a retrospectiva do Spotify pra quem tem podcast, e a gente abriu a do Vai Tomar ao vivo. / Ouviu de fone? Conta pra gente se o microfone novo do Bruno fez diferença." + rodapé fixo.
  Subir: `nohup python3 edicao/servidor_aprovacao.py descricao-ep-84.html descricao-ep-84-aprovada.json 8817 &` (na raiz do repo). Se ele salvar a v2, o JSON novo não tem o título: o título vem da v1.
- Falta: capas na pasta 84; depois `descricao-ep-84.md`, transcrição pra `transcricoes/84-a-gente-precisa-de-escassez/`, commit e `/publicar-episodio-vtnsc` (Task X: publicar hoje 17:50).

## 11/12 ~14h10: corte 1 APROVADO sem alterações (pelo chat)
- Áudio final = `Temporada 6/84/Episódio 84 - corte 1 (normalizado).mp3`, sem mexer.
- Descrição: ele pediu título + descrição v2 pra mandar pra Paula fazer a capa (tratar a v2 como a que vai subir; confirmar se ele mudar algo).
- Falta só a capa da Paula na pasta 84 → descricao-ep-84.md, transcrição, commit, /publicar-episodio-vtnsc.
- 11/12 14h08: descrição FINAL salva por ele (mudou a 1ª frase: "para os produtores de podcast", "Vai Tomar no seu cunhado"). Cópia em descricao-ep-84-aprovada-v2.json e descricao-ep-84.md. Paula já recebeu o texto pra capa.
- 11/12 ~17h45: PUBLICADO como rascunho no Spreaker 76993146 e YouTube privado Djlmkkhxwns (thumbnail ok). Falta ele publicar/trocar visibilidade, post no Instagram pelo celular; depois conferir por API e concluir no Task X (nota → 85).
- 11/12 ~18h10: NO AR. Spreaker publicado, YouTube público (conferidos por API), Instagram postado por ele. Task X: avulsa concluída, recorrentes com nota 85. Episódio fechado.

- 16/12/2026: WAVs intermediários apagados com ok dele; trilhas, vinheta e efeitos em wav foram pra ../ep-85/. Pra refazer: stems.sh → denoise.sh → mudos.py → grito.py → master.sh.
