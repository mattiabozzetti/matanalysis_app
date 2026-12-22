# Report statistico — Chinedu, Mickels e Anaya

**Lettura:** per ogni record disponibile, tutte le metriche mostrate sono espresse per 90 minuti quando quantitative e corrette per possesso. Percentile e z-score sono calcolati nel campionato, ruolo e stagione del record. Z-score positivo indica sopra la media del riferimento; negativo sotto la media.

## Metodo

- Fonte principale: `players_enriched_with_clusters.csv.gz` del progetto. Ogni percentile confronta il calciatore con il gruppo dello stesso ruolo, campionato e stagione, limitato a giocatori con almeno 700 minuti. La numerosità del gruppo è indicata per ogni riga.
- Volumi possession-adjusted con la formula esistente nell’app (sigmoid k=8, gamma=0,35): valori difensivi/off-ball corretti con `1+0,35s`, valori on-ball con `1−0,35s`. Le percentuali e gli indicatori di qualità (`xGC`, `xGPS`) non sono corretti.
- Per errori e palloni persi, percentile e z-score sono invertiti: valori più alti indicano meno errori/perdite. `—` indica metrica non disponibile o riferimento insufficiente.
- I nomi e le stagioni sono ricavati dal dataset; gli aggiornamenti di club riportati in nota sono fonti esterne e non sono usati per calcolare percentili.

## Riepilogo dei campioni

| Giocatore | Record nel dataset | Ruolo | Minuti | Cluster | Gruppo riferimento n |
|---|---|---|---:|---|---:|
| Stephen Chinedu | Radnik Surdulica — Super Lig, 2025-2026 | CF (FW) | 733 | Target Forward | 35 |
| Joy-Lance Mickels | Al-Faisaly FC — Saudi First Division, 2023-2024 | LAM (W) | 2586 | Carrying Winger | 56 |
| Julian Esteban Anaya Zea | Tecnico Universitario — Liga Pro, 2026 | CB (CB) | 3281 | Conservative CB | 67 |

## Stephen Chinedu — Radnik Surdulica, Super Lig 2025-2026

Ruolo: **CF / FW** · minuti: **733** · cluster: **Target Forward** · riferimento: **n=35** giocatori (≥700′).

| Metrica | pAdj /90 | Percentile locale | z-score |
|---|---:|---:|---:|
| Goals | 0.12 | 11.4 | -1.24 |
| Chances | 1.28 | 45.7 | -0.25 |
| Shots | 1.53 | 28.6 | -0.61 |
| Shots on target | 0.51 | 11.4 | -1.13 |
| Goals by head | 0.12 | 78.3 | 0.34 |
| xG (expected goals) | 0.18 | 11.4 | -1.24 |
| xGC (xG conversion) | 0.74 | 34.3 | -0.51 |
| xGPS (xG per shot) | 0.11 | 5.7 | -1.57 |
| Actions in opponent's box | 6.63 | 71.4 | 0.37 |
| Shots from the penalty area | 1.15 | 22.9 | -0.77 |
| Headers | 0.26 | 27.3 | -0.77 |
| Headers on target | 0.12 | 29.0 | -0.69 |
| Air challenges | 5.90 | 42.9 | -0.36 |
| Air challenges won, % | 0.28 | 42.9 | -0.31 |
| Attacking challenges | 19.66 | 71.4 | 0.59 |
| Attacking challenges won, % | 0.36 | 48.6 | -0.21 |
| Passes | 17.75 | 40.0 | -0.49 |
| Passes accurate, % | 0.70 | 28.6 | -0.51 |
| Key passes | 0.38 | 25.7 | -0.78 |
| Passes for a shot | 0.63 | 48.6 | -0.23 |
| Progressive passes | 2.68 | 37.1 | -0.37 |

## Joy-Lance Mickels — Al-Faisaly FC, Saudi First Division 2023-2024

Ruolo: **LAM / W** · minuti: **2586** · cluster: **Carrying Winger** · riferimento: **n=56** giocatori (≥700′).

| Metrica | pAdj /90 | Percentile locale | z-score |
|---|---:|---:|---:|
| Goals | 0.21 | 64.2 | 0.17 |
| xG (expected goals) | 0.24 | 82.1 | 0.75 |
| Actions in opponent's box | 4.93 | 80.4 | 0.67 |
| Key passes | 1.01 | 51.8 | 0.12 |
| Dribbles | 3.00 | 17.9 | -1.00 |
| Dribbles successful, % | 0.51 | 32.1 | -0.41 |
| Dribbling in the final third | 1.75 | 25.0 | -0.76 |
| Dribbling in the final third successful, % | 0.48 | 35.7 | -0.21 |
| Crosses | 1.82 | 57.1 | 0.05 |
| Crosses accurate | 0.59 | 74.1 | 0.63 |
| Chances created | 0.87 | 67.9 | 0.39 |
| Passes into the penalty box | 2.31 | 28.6 | -0.57 |
| xA | 0.23 | 51.8 | 0.14 |
| Defensive challenges | 3.85 | 28.6 | -0.53 |
| Defensive challenges won, % | 0.34 | 25.0 | -0.71 |
| Tackles | 2.32 | 37.5 | -0.42 |
| Interceptions | 1.87 | 39.3 | -0.45 |
| Ball recoveries | 1.66 | 44.6 | -0.41 |
| Lost balls | -8.07 | 41.1 | -0.26 |

## Julian Esteban Anaya Zea — Tecnico Universitario, Liga Pro 2026

Ruolo: **CB / CB** · minuti: **3281** · cluster: **Conservative CB** · riferimento: **n=67** giocatori (≥700′).

| Metrica | pAdj /90 | Percentile locale | z-score |
|---|---:|---:|---:|
| Headers | 0.35 | 69.7 | 0.58 |
| Headers on target | 0.12 | 79.2 | 0.45 |
| Air challenges | 3.05 | 70.1 | 0.51 |
| Air challenges won, % | 0.63 | 65.7 | 0.42 |
| Passes | 28.81 | 16.4 | -1.09 |
| Passes accurate, % | 0.81 | 38.8 | -0.52 |
| Progressive passes | 6.80 | 13.4 | -1.01 |
| Defensive challenges | 3.79 | 58.2 | 0.10 |
| Defensive challenges won, % | 0.63 | 62.7 | 0.38 |
| Tackles | 0.95 | 62.7 | 0.17 |
| Interceptions | 1.66 | 26.9 | -0.76 |
| Ball recoveries | 4.87 | 41.8 | -0.18 |
| Progressive passes accurate, % | 0.49 | 7.5 | -1.69 |
| Long passes | 3.37 | 59.7 | 0.24 |
| Long passes accurate, % | 0.37 | 44.8 | -0.21 |
| Super long passes | 1.02 | 70.1 | 0.35 |
| Super long passes accurate, % | 0.29 | 52.2 | -0.06 |
| Lost balls in own half | -0.24 | 98.5 | 2.00 |

## Copertura e contesto attuale

- **Stephen Chinedu:** il dataset contiene un solo campione, Radnik Surdulica 2025–26 (733′, ruolo CF). Le fonti esterne lo collocano al Pakhtakor nel 2026 dopo un passaggio al Surkhon; il progetto non include dati della Superliga uzbeka per calcolare percentili Pakhtakor comparabili. [Notizia sul trasferimento al Pakhtakor](https://africasoccer.com/stephen-chinedu-nigeria-croatia-striker-joins-pakhtakor-on-loan-from-surkhon/)
- **Joy-Lance Mickels:** il dataset contiene un solo record, Al-Faisaly 2023–24 (2.586′, LAM). Non contiene le sue stagioni successive al Sabah; quindi i numeri qui non descrivono il suo rendimento recente in Azerbaijan. [Profilo e dati Sabah 2026–27](https://darbah.com/en/player/j-mickels-127602/)
- **Julian Esteban Anaya Zea:** il dataset contiene il 2026 con Técnico Universitario, Liga Pro Ecuador (3.281′, CB). Il profilo quantitativo è quindi un campione pieno di stagione solare e si confronta con i centrali della Liga Pro 2026. [Profilo giocatore](https://vjstats.com/players/18743/julian-esteban-anaya-zea)

Non ho sostituito i campioni mancanti con statistiche aggregate da siti esterni: i loro denominatori/definizioni possono differire e non permetterebbero percentili e z-score omogenei.

## CSV

- [Sintesi dei campioni](REPORT_STEVE_MICKELS_ANAYA_SINTESI.csv)
- [Metriche complete](REPORT_STEVE_MICKELS_ANAYA_METRICHE.csv)
