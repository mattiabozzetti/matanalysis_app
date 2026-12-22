# Shortlist scouting — centrocampista box-to-box

**Obiettivo:** individuare un centrocampista centrale per ABHA/ABBA 2026–27 capace di unire lavoro difensivo e presenza costante in area. Questa è una shortlist quantitativa iniziale: piede, contratto, costo e disponibilità vanno verificati prima di trasformarla in una lista di mercato.

## Metodo

- Fonte: `data/processed/players_enriched.csv.gz` presente nel progetto.
- Campione: ruoli MF, almeno 700 minuti, stagioni 2025–26 e 2026–27 più stagioni ad anno solare 2025 e 2026. Si usa il singolo record stagione/campionato; i record di stagioni diverse non vengono aggregati.
- Ogni metrica viene trasformata in z-score rispetto ai centrocampisti dello stesso campionato e della stessa stagione. Lo z-score indica quante deviazioni standard il dato è sopra o sotto la media del gruppo.
- Per i volumi on-ball e off-ball è applicata la correzione di possesso già presente nell’app (`sigmoid_possession_adjust_series`, k=8, gamma=0,35). Le percentuali di riuscita non vengono corrette.
- Indice di lavoro: media di intercetti, contrasti difensivi e loro riuscita, tackle, recuperi totali e nella metà avversaria, duelli totali e loro riuscita.
- Indice area: media di gol, xG, azioni in area avversaria, tiri dall’area e passaggi in area.
- Progressione: media di dribbling, carry e passaggi progressivi.
- Ordinamento esplorativo: 40% lavoro + 45% area + 15% progressione. La quota area è volutamente alta. Requisito minimo: indici lavoro e area entrambi sopra la media (+0,25 e +0,50 z rispettivamente).

La correzione di possesso mitiga il vantaggio/svantaggio dovuto al contesto di squadra; non rende automaticamente confrontabili i livelli dei campionati. Gli z-score servono per riconoscere profili forti nel proprio campionato, non per dire che un dato grezzo di una lega vale quanto quello di un’altra.

## Prima shortlist

I valori per 90 sono grezzi dal dataset; gli indici tra parentesi sono z-score medi per dimensione.

| Giocatore | Squadra / campionato | Stagione, min | Lavoro z | Area z | Progressione z | Lettura iniziale |
|---|---|---:|---:|---:|---:|---|
| **Matheus Bianqui** | Grêmio Novorizontino, Brasile Série B | 2026, 2.016 | **+2,12** | **+2,86** | +1,26 | Profilo più completo e meglio allineato al brief. 4,69 intercetti, 7,77 contrasti difensivi, 4,38 tackle, 5,31 azioni in area, 0,28 xG e 0,31 gol per 90; 8,21 passaggi progressivi. Destro, 28 anni; Transfermarkt riporta contratto fino al 31/12/2026 sia con Novorizontino sia con Coritiba (prestito). Però la stampa brasiliana riferisce che entrambi i contratti arrivano a scadenza e che il giocatore vorrebbe restare: la situazione va verificata. |
| **Ivaylo Chochev** | Ludogorets, Bulgaria First League | 2025–26, 2.844 | +0,59 | **+3,75** | −1,17 | Presenza in area eccezionale: 8,64 azioni in area, 0,53 xG e 0,54 gol per 90; buona attività difensiva (4,18 intercetti, 6,99 contrasti, 3,23 tackle). Meno convincente nella progressione/carry, quindi mezzala d’inserimento più che box-to-box dinamico. Da controllare età, costo e durata contrattuale. |
| **Malcom Edjouma** | Qingdao Hainiu, Cina CSL | 2026, 2.315 | +1,10 | **+1,99** | **+2,53** | Interessante combinazione di lavoro, conduzione e progressione: 4,47 dribbling e 10,26 passaggi progressivi per 90; area più moderata (2,68 azioni, 0,25 xG). Notizie di dicembre 2026 lo danno diretto al Chengdu Rongcheng dopo una clausola legata alla retrocessione di Qingdao: disponibilità e nuovo contratto da chiarire. |
| **Sergej Milinković-Savić** | Al-Hilal, Saudi Pro League | 2025–26, 3.130 | +0,76 | **+2,81** | +0,50 | Benchmark d’élite per il ruolo e per il campionato obiettivo: 7,27 azioni in area, 0,36 xG, 4,40 passaggi in area per 90. Profilo molto completo ma non realistico come acquisto ordinario; usarlo soprattutto come riferimento di rendimento. |
| **Vladan Bubanja** | Rapid București, Romania SuperLiga | 2026–27, 1.011 | **+1,48** | **+1,65** | +0,26 | Opzione da approfondire: 4,81 recuperi, 2,40 recuperi nella metà avversaria, 5,79 azioni in area e 2,05 tiri dall’area per 90; xG 0,27. Destro, 27 anni, 1,93 m. In prestito dall’Orenburg, scadenza Rapid 30/06/2027 e opzione d’acquisto: acquisizione da discutere con il club titolare. |
| **Nikita Krivtsov** | Krasnodar, Russia Premier League | 2025–26, 1.632 | **+1,06** | **+2,13** | −0,41 | Buon equilibrio tra recuperi e inserimenti: 4,80 intercetti, 8,88 contrasti difensivi, 4,03 tackle; 6,67 azioni in area, 0,25 xG e 0,39 gol per 90. Valutare accessibilità: la copertura web indica un contratto lungo con Krasnodar, quindi non va trattato come opportunità in scadenza. |
| **Scott McTominay** | Napoli, Serie A | 2025–26, 2.907 | +0,67 | +1,93 | +0,81 | Benchmark alto e completo: 4,86 azioni in area, 0,36 xG, 0,31 gol, buona progressione. Più utile per fissare il profilo ideale che come target accessibile. |

## Priorità operative

1. **Bianqui** — da contattare/verificare per primo: coincide con il profilo statistico e può avere una finestra contrattuale favorevole a fine 2026, ma Novorizontino punta a trattenerlo e la proprietà dei diritti va chiarita.
2. **Bubanja** — monitorare per l’estate 2027: scadenza del prestito e opzione d’acquisto possono aprire una trattativa, ma i diritti restano all’Orenburg fino al 2028.
3. **Chochev** — valutare come profilo esperto d’inserimento se il requisito prioritario è area/gol; meno adatto se serve copertura di campo e conduzione.
4. **Edjouma** — ricalcolare sul nuovo club/campionato dopo il trasferimento; i dati 2026 sono una buona indicazione di capacità ma non risolvono la disponibilità.
5. **Krivtsov / SMS / McTominay** — riferimenti di rendimento o profili difficili, da non confondere con target economici.

## Da verificare con video e mercato

- Confermare ruolo reale e compiti: mezzala box-to-box, non solo mediano o trequartista classificato MF.
- Video su timing degli inserimenti, reazione alla perdita, copertura laterale, qualità del primo controllo e scelta nell’ultimo terzo.
- Verificare piede dominante, nazionalità/passaporto, ingaggio, valore richiesto, status di prestito e titolarità dei diritti.
- Per i campionati ad anno solare, controllare la finestra effettiva di fine contratto: anno solare 2026 non equivale automaticamente a stagione europea 2026–27.

## Fonti mercato consultate

- [Transfermarkt — Matheus Bianqui](https://www.transfermarkt.com/matheus-bianqui/profil/spieler/634737)
- [ge.globo — situazione contrattuale e intenzione di Bianqui (25/11/2026)](https://ge.globo.com/sp/tem-esporte/futebol/times/novorizontino/noticia/2026/11/25/bianqui-manifesta-desejo-de-permanecer-no-novorizontino-temos-tudo-para-seguir-juntos.ghtml)
- [Transfermarkt — Vladan Bubanja](https://www.transfermarkt.com/vladan-bubanja/profil/spieler/489824)
- [Notizia sul trasferimento di Malcom Edjouma](https://m.dongqiudi.com/en/news/318074)
