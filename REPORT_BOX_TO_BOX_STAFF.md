# Dossier scouting — centrocampisti box-to-box

**Finalità:** ranking quantitativo per revisione staff. I valori sono riferiti alla migliore stagione utilizzabile per ciascun nome richiesto (almeno 700 minuti); non sono medie multi-stagione. La stagione scelta è indicata per ogni riga.

## Metodo e lettura

- Dataset: `players_enriched_with_clusters.csv.gz` del progetto; ruoli centrali `MF`; stagioni 2025–26, 2026–27, 2025 e 2026; minimo 700 minuti.
- Metriche di volume per 90 possession-adjusted con la formula dell’app (sigmoid, k=8, gamma=0,35): volumi off-ball moltiplicati per (1 + 0,35s), volumi on-ball per (1 − 0,35s). Percentuali di riuscita non corrette.
- Percentile e z-score sono calcolati separatamente dentro **ruolo MF + campionato + stagione**. Il percentile serve a leggere la posizione locale; non va confrontato direttamente tra campionati. Il ranking cross-league usa gli z-score.
- Indice lavoro = media di intercetti, contrasti difensivi e riuscita, tackle, recuperi totali e metà avversaria, duelli e riuscita. Indice area = gol, xG, azioni in area, tiri dall’area, passaggi in area. Progressione = dribbling, carry, passaggi progressivi. Score = 40% lavoro + 45% area + 15% progressione.
- Il cluster descrive stile/ruolo comportamentale, non qualità né valore di mercato. Campioni sotto 1.000 minuti vanno considerati più incerti. Per metriche mancanti il composito è media dei valori disponibili.

## Ranking sintetico

| # | Giocatore | Squadra | Campionato / stagione | Ruolo | Min | Cluster | Lavoro z | Area z | Progressione z | Score z | Lettura |
|---:|---|---|---|---|---:|---|---:|---:|---:|---:|---|
| 1 | Matheus Bianqui | Grêmio Novorizontino | Brasileiro Serie B / 2026 | RCDM | 2016 | Ball-Winner | 2.19 | 2.86 | 1.26 | **2.35** | Completo |
| 2 | Malcom Edjouma | Qingdao Hainiu | CSL / 2026 | LCDM | 2315 | Creative CM | 1.20 | 1.99 | 2.53 | **1.75** | Completo |
| 3 | Ivaylo Chochev | Ludogorets Razgrad | First League / 2025-2026 | RCM | 2844 | Creative CM | 0.41 | 3.75 | -1.17 | **1.68** | Completo |
| 4 | David Vasquez | San Diego FC | MLS / 2026 | LCM | 1089 | Creative CM | 0.91 | 2.47 | 0.04 | **1.48** | Completo |
| 5 | Vertti Hanninen | Gnistan | Veikkausliiga / 2025 | RCM | 707 | Creative CM | 0.90 | 2.15 | 0.73 | **1.44** | Completo |
| 6 | Lucas Acosta Moreno | Liverpool | Primera Division / 2026 | RCM | 772 | Ball-Winner | 1.74 | 0.87 | 1.96 | **1.38** | Completo |
| 7 | Vladan Bubanja | FC Rapid 1923 | Romania Superliga / 2026-2027 | RCM | 1011 | Creative CM | 1.48 | 1.65 | 0.26 | **1.37** | Completo |
| 8 | Mady Camara | PAOK | Stoiximan Super League / 2025-2026 | RCDM | 724 | Holding MF | 0.69 | 2.37 | -0.40 | **1.28** | Completo |
| 9 | Mandaca | EC Juventude | Brasileiro Serie B / 2026 | LCDM | 1211 | Creative CM | 0.67 | 1.74 | 1.49 | **1.28** | Completo |
| 10 | Silas Andersen | Hacken | Allsvenskan / 2026 | LCDM | 869 | Deep-Lying PM | 0.64 | 1.76 | 1.47 | **1.27** | Completo |
| 11 | Samy Olivier Chouchane | Dijon FCO | Ligue 2 / 2026-2027 | RCM | 754 | Advanced PM | 0.23 | 2.29 | 0.90 | **1.26** | Area > lavoro |
| 12 | Nikita Krivtsov | FC Krasnodar | Premier League / 2025-2026 | RCDM | 1632 | Box-to-Box | 0.89 | 2.13 | -0.41 | **1.25** | Completo |
| 13 | Petros Mantalos | AEK Athens | Stoiximan Super League / 2025-2026 | RCDM | 1323 | Advanced PM | 0.19 | 2.07 | 1.62 | **1.25** | Area > lavoro |
| 14 | Sebastian Berhalter | Vancouver Whitecaps | MLS / 2026 | RCDM | 1238 | Advanced PM | 0.23 | 2.25 | 0.67 | **1.21** | Area > lavoro |
| 15 | Nelson Ishiwatari | Sint-Truidense VV | Jupiler Pro League / 2026-2027 | RCDM | 819 | Ball-Winner | 1.66 | 0.90 | 0.14 | **1.09** | Completo |
| 16 | Antonis Siatounis | Benevento Calcio | Serie B / 2026-2027 | RCM | 1026 | Creative CM | 0.56 | 1.51 | -0.99 | **0.76** | Completo |
| 17 | Timi Max Elšnik | Crvena Zvezda | Super Lig / 2025-2026 | LCDM | 2120 | Advanced PM | 0.91 | 0.33 | 0.07 | **0.52** | Lavoro > area |
| 18 | Brandon Ndezi | Dijon FCO | Ligue 2 / 2026-2027 | LCM | 1264 | Holding MF | 0.77 | -0.41 | 0.98 | **0.27** | Lavoro > area |
| 19 | Kartal Kayra Yılmaz | Besiktas JK | Turkish Super Lig / 2025-2026 | RCDM | 584 | nan | 0.31 | -0.21 | 0.49 | **0.10** | Lavoro > area |

## Matrice metrica completa

Ogni cella riporta **valore pAdj / percentile locale / z-score locale**. `—` indica dato non disponibile o riferimento insufficiente. I dati grezzi restano riproducibili dai file CSV allegati, che includono anche i campi separati.

### Lavoro difensivo e duelli

| # | Giocatore | Campionato / stagione | Cluster | Interceptions | Defensive challenges | Defensive challenges won, % | Tackles | Ball recoveries | Ball recoveries in opponent's half | Challenges | Challenges won, % |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Matheus Bianqui | Brasileiro Serie B / 2026 | Ball-Winner | 4.51 / 97.73 / 2.80 | 7.48 / 98.86 / 2.74 | 0.60 / 90.91 / 1.36 | 4.22 / 98.86 / 3.76 | 4.55 / 92.05 / 1.29 | 1.76 / 85.23 / 1.19 | 14.35 / 100.00 / 3.59 | 0.57 / 80.68 / 0.77 |
| 2 | Malcom Edjouma | CSL / 2026 | Creative CM | 2.18 / 70.91 / 0.57 | 7.09 / 98.18 / 2.09 | 0.51 / 76.36 / 0.56 | 2.66 / 89.09 / 1.13 | 4.36 / 81.82 / 0.75 | 1.66 / 76.36 / 0.56 | 16.65 / 100.00 / 3.73 | 0.52 / 60.00 / 0.21 |
| 3 | Ivaylo Chochev | First League / 2025-2026 | Creative CM | 4.79 / 38.27 / -0.23 | 8.02 / 49.38 / -0.09 | 0.60 / 96.30 / 1.59 | 3.70 / 38.27 / -0.33 | 3.99 / 44.44 / -0.29 | 1.34 / 53.09 / 0.08 | 19.05 / 87.65 / 1.27 | 0.59 / 90.12 / 1.29 |
| 4 | David Vasquez | MLS / 2026 | Creative CM | 2.19 / 61.34 / 0.15 | 6.58 / 98.32 / 2.30 | 0.46 / 23.53 / -0.62 | 2.65 / 94.12 / 1.78 | 4.02 / 68.91 / 0.36 | 2.19 / 92.44 / 1.29 | 13.34 / 100.00 / 3.30 | 0.44 / 10.08 / -1.25 |
| 5 | Vertti Hanninen | Veikkausliiga / 2025 | Creative CM | 2.85 / 92.86 / 1.33 | 5.33 / 85.71 / 1.22 | 0.51 / 69.05 / 0.50 | 2.25 / 97.62 / 2.09 | 4.26 / 66.67 / 0.52 | 2.01 / 90.48 / 0.98 | 9.95 / 97.62 / 1.60 | 0.44 / 21.43 / -1.05 |
| 6 | Lucas Acosta Moreno | Primera Division / 2026 | Ball-Winner | 4.93 / 99.61 / 3.39 | 11.43 / 99.61 / 4.31 | 0.41 / 15.95 / -1.05 | 5.78 / 99.61 / 5.13 | 2.77 / 14.01 / -1.11 | 0.60 / 1.95 / -1.83 | 26.47 / 100.00 / 6.84 | 0.39 / 4.67 / -1.78 |
| 7 | Vladan Bubanja | Romania Superliga / 2026-2027 | Creative CM | 2.79 / 86.96 / 0.92 | 6.85 / 100.00 / 1.93 | 0.59 / 95.65 / 1.36 | 2.34 / 84.78 / 1.03 | 4.87 / 80.43 / 0.74 | 2.43 / 91.30 / 1.31 | 14.68 / 100.00 / 3.60 | 0.58 / 84.78 / 0.92 |
| 8 | Mady Camara | Stoiximan Super League / 2025-2026 | Holding MF | 1.82 / 25.45 / -0.69 | 6.28 / 78.18 / 0.82 | 0.56 / 92.73 / 1.10 | 1.54 / 29.09 / -0.64 | 4.89 / 89.09 / 1.02 | 1.96 / 85.45 / 0.81 | 11.88 / 92.73 / 1.29 | 0.64 / 96.36 / 1.80 |
| 9 | Mandaca | Brasileiro Serie B / 2026 | Creative CM | 3.27 / 93.18 / 1.25 | 5.06 / 81.82 / 0.84 | 0.54 / 76.14 / 0.66 | 1.86 / 72.73 / 0.32 | 3.42 / 51.14 / 0.02 | 1.34 / 56.82 / 0.16 | 12.36 / 96.59 / 2.61 | 0.48 / 25.00 / -0.47 |
| 10 | Silas Andersen | Allsvenskan / 2026 | Deep-Lying PM | 2.74 / 79.63 / 0.68 | 5.16 / 81.48 / 0.65 | 0.51 / 46.30 / -0.01 | 2.32 / 87.04 / 1.03 | 4.74 / 75.93 / 0.49 | 2.21 / 85.19 / 0.75 | 11.70 / 96.30 / 1.84 | 0.50 / 37.04 / -0.30 |
| 11 | Samy Olivier Chouchane | Ligue 2 / 2026-2027 | Advanced PM | 1.40 / 15.22 / -1.01 | 5.36 / 80.43 / 0.78 | 0.43 / 17.39 / -1.03 | 3.19 / 100.00 / 2.53 | 3.70 / 45.65 / -0.25 | 1.53 / 58.70 / 0.02 | 11.87 / 91.30 / 1.61 | 0.47 / 21.74 / -0.84 |
| 12 | Nikita Krivtsov | Premier League / 2025-2026 | Box-to-Box | 5.32 / 76.47 / 0.87 | 9.84 / 93.38 / 1.72 | 0.50 / 58.09 / 0.15 | 4.47 / 93.38 / 1.75 | 4.64 / 80.88 / 0.79 | 1.22 / 45.59 / -0.27 | 18.40 / 95.59 / 1.95 | 0.52 / 52.21 / 0.13 |
| 13 | Petros Mantalos | Stoiximan Super League / 2025-2026 | Advanced PM | 1.70 / 20.00 / -0.81 | 4.98 / 52.73 / -0.02 | 0.55 / 90.91 / 1.06 | 1.70 / 34.55 / -0.45 | 3.34 / 30.91 / -0.51 | 1.70 / 72.73 / 0.37 | 11.07 / 87.27 / 0.97 | 0.58 / 83.64 / 0.90 |
| 14 | Sebastian Berhalter | MLS / 2026 | Advanced PM | 1.72 / 28.57 / -0.60 | 4.54 / 72.27 / 0.57 | 0.52 / 60.50 / 0.26 | 1.56 / 52.10 / -0.09 | 3.83 / 61.34 / 0.17 | 2.42 / 94.96 / 1.71 | 7.11 / 62.18 / 0.16 | 0.49 / 36.13 / -0.33 |
| 15 | Nelson Ishiwatari | Jupiler Pro League / 2026-2027 | Ball-Winner | 2.88 / 74.29 / 0.69 | 9.12 / 100.00 / 2.51 | 0.58 / 88.57 / 0.92 | 3.73 / 100.00 / 2.43 | 7.32 / 97.14 / 1.99 | 2.52 / 88.57 / 1.28 | 15.49 / 100.00 / 2.85 | 0.57 / 77.14 / 0.60 |
| 16 | Antonis Siatounis | Serie B / 2026-2027 | Creative CM | 1.77 / 48.28 / -0.07 | 6.15 / 93.10 / 1.42 | 0.58 / 84.48 / 1.02 | 2.33 / 87.93 / 1.01 | 2.89 / 27.59 / -0.66 | 1.58 / 51.72 / 0.18 | 11.27 / 93.10 / 1.47 | 0.51 / 53.45 / 0.07 |
| 17 | Timi Max Elšnik | Super Lig / 2025-2026 | Advanced PM | 5.11 / 53.62 / -0.00 | 9.14 / 75.36 / 0.72 | 0.59 / 94.20 / 1.20 | 5.22 / 95.65 / 1.65 | 4.97 / 68.12 / 0.36 | 2.28 / 91.30 / 1.25 | 17.63 / 88.41 / 1.32 | 0.57 / 75.36 / 0.80 |
| 18 | Brandon Ndezi | Ligue 2 / 2026-2027 | Holding MF | 2.20 / 63.04 / 0.18 | 6.01 / 91.30 / 1.32 | 0.59 / 80.43 / 0.96 | 2.36 / 84.78 / 1.12 | 4.19 / 67.39 / 0.21 | 1.52 / 56.52 / -0.00 | 12.49 / 95.65 / 1.89 | 0.56 / 73.91 / 0.46 |
| 19 | Kartal Kayra Yılmaz | Turkish Super Lig / 2025-2026 | nan | 3.86 / 40.54 / -0.36 | 8.84 / 85.14 / 0.83 | 0.42 / 20.27 / -0.81 | 5.14 / 93.24 / 1.58 | 4.34 / 67.57 / 0.45 | 1.45 / 78.38 / 0.52 | 14.45 / 74.32 / 0.59 | 0.50 / 40.54 / -0.35 |

Formato celle: valore pAdj / percentile / z-score.
### Presenza e produzione in area

| # | Giocatore | Campionato / stagione | Cluster | Goals | xG (expected goals) | Actions in opponent's box | Shots from the penalty area | Passes into the penalty box |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | Matheus Bianqui | Brasileiro Serie B / 2026 | Ball-Winner | 0.32 / 100.00 / 2.57 | 0.29 / 100.00 / 3.56 | 5.51 / 100.00 / 5.55 | 1.26 / 97.67 / 2.88 | 1.26 / 54.55 / -0.29 |
| 2 | Malcom Edjouma | CSL / 2026 | Creative CM | 0.24 / 96.88 / 1.88 | 0.26 / 100.00 / 2.87 | 2.81 / 98.18 / 2.62 | 1.23 / 100.00 / 2.78 | 1.60 / 60.00 / -0.22 |
| 3 | Ivaylo Chochev | First League / 2025-2026 | Creative CM | 0.46 / 100.00 / 4.22 | 0.45 / 100.00 / 5.26 | 7.37 / 100.00 / 4.85 | 2.02 / 100.00 / 5.14 | 1.05 / 29.63 / -0.70 |
| 4 | David Vasquez | MLS / 2026 | Creative CM | 0.22 / 91.25 / 1.55 | 0.31 / 98.32 / 3.35 | 4.44 / 100.00 / 4.63 | 1.33 / 100.00 / 3.13 | 1.33 / 51.26 / -0.30 |
| 5 | Vertti Hanninen | Veikkausliiga / 2025 | Creative CM | 0.55 / 100.00 / 4.44 | 0.20 / 97.62 / 1.86 | 2.45 / 95.24 / 1.32 | 0.95 / 95.12 / 1.68 | 5.44 / 92.86 / 1.45 |
| 6 | Lucas Acosta Moreno | Primera Division / 2026 | Ball-Winner | — / — / — | 0.14 / 80.78 / 0.93 | 2.15 / 92.40 / 1.66 | 0.45 / 74.24 / 0.22 | 3.16 / 81.32 / 0.68 |
| 7 | Vladan Bubanja | Romania Superliga / 2026-2027 | Creative CM | 0.09 / 28.57 / -0.70 | 0.27 / 95.65 / 1.87 | 5.72 / 100.00 / 4.56 | 2.03 / 100.00 / 3.12 | 1.15 / 32.61 / -0.58 |
| 8 | Mady Camara | Stoiximan Super League / 2025-2026 | Holding MF | — / — / — | 0.25 / 98.18 / 3.01 | 3.59 / 100.00 / 3.64 | 1.42 / 100.00 / 3.36 | 0.87 / 32.73 / -0.55 |
| 9 | Mandaca | Brasileiro Serie B / 2026 | Creative CM | 0.15 / 76.60 / 0.33 | 0.24 / 97.73 / 2.69 | 3.05 / 97.70 / 2.49 | 1.26 / 98.84 / 2.89 | 2.23 / 78.41 / 0.31 |
| 10 | Silas Andersen | Allsvenskan / 2026 | Deep-Lying PM | 0.30 / 97.37 / 2.34 | 0.45 / 100.00 / 3.92 | 2.34 / 85.19 / 0.78 | 1.42 / 96.30 / 2.05 | 1.94 / 48.15 / -0.28 |
| 11 | Samy Olivier Chouchane | Ligue 2 / 2026-2027 | Advanced PM | 0.34 / 95.24 / 1.98 | 0.37 / 100.00 / 3.12 | 2.45 / 95.65 / 1.88 | 1.55 / 97.73 / 2.60 | 5.11 / 95.65 / 1.86 |
| 12 | Nikita Krivtsov | Premier League / 2025-2026 | Box-to-Box | 0.35 / 100.00 / 3.22 | 0.22 / 94.07 / 1.77 | 5.95 / 100.00 / 3.75 | 1.13 / 96.97 / 2.34 | 1.68 / 47.79 / -0.42 |
| 13 | Petros Mantalos | Stoiximan Super League / 2025-2026 | Advanced PM | 0.18 / 94.29 / 1.30 | 0.25 / 100.00 / 3.17 | 1.73 / 89.09 / 1.05 | 0.74 / 90.00 / 1.19 | 7.54 / 100.00 / 3.66 |
| 14 | Sebastian Berhalter | MLS / 2026 | Advanced PM | 0.41 / 100.00 / 4.06 | 0.19 / 94.96 / 1.50 | 1.07 / 62.07 / 0.04 | 0.68 / 83.04 / 0.93 | 8.21 / 100.00 / 4.73 |
| 15 | Nelson Ishiwatari | Jupiler Pro League / 2026-2027 | Ball-Winner | 0.20 / 76.47 / 0.48 | 0.25 / 94.29 / 1.67 | 2.40 / 87.88 / 1.26 | 1.20 / 96.43 / 1.67 | 1.00 / 40.00 / -0.57 |
| 16 | Antonis Siatounis | Serie B / 2026-2027 | Creative CM | 0.41 / 100.00 / 3.36 | 0.28 / 96.55 / 2.46 | 2.71 / 94.74 / 1.31 | 1.24 / 94.44 / 1.58 | 0.33 / 3.45 / -1.14 |
| 17 | Timi Max Elšnik | Super Lig / 2025-2026 | Advanced PM | 0.07 / 19.57 / -0.84 | 0.12 / 59.42 / 0.14 | 2.71 / 81.16 / 0.97 | 0.39 / 45.45 / -0.23 | 6.06 / 91.30 / 1.60 |
| 18 | Brandon Ndezi | Ligue 2 / 2026-2027 | Holding MF | 0.07 / 9.52 / -0.98 | 0.08 / 52.17 / -0.23 | 1.06 / 58.70 / -0.01 | 0.40 / 52.27 / -0.29 | 0.93 / 41.30 / -0.53 |
| 19 | Kartal Kayra Yılmaz | Turkish Super Lig / 2025-2026 | nan | — / — / — | 0.04 / 17.57 / -0.77 | 0.74 / 25.68 / -0.82 | — / — / — | 3.84 / 82.43 / 0.95 |

Formato celle: valore pAdj / percentile / z-score.
### Progressione

| # | Giocatore | Campionato / stagione | Cluster | Dribbles | Carry | Progressive passes |
|---:|---|---|---|---:|---:|---:|
| 1 | Matheus Bianqui | Brasileiro Serie B / 2026 | Ball-Winner | 0.83 / 50.00 / -0.18 | 1.26 / 100.00 / 4.16 | 8.52 / 47.73 / -0.20 |
| 2 | Malcom Edjouma | CSL / 2026 | Creative CM | 4.69 / 100.00 / 4.39 | — / — / — | 10.77 / 81.82 / 0.67 |
| 3 | Ivaylo Chochev | First League / 2025-2026 | Creative CM | 1.21 / 24.69 / -0.85 | 0.97 / 17.28 / -0.96 | 5.15 / 3.70 / -1.72 |
| 4 | David Vasquez | MLS / 2026 | Creative CM | 2.07 / 93.28 / 1.85 | — / — / — | 4.66 / 1.68 / -1.77 |
| 5 | Vertti Hanninen | Veikkausliiga / 2025 | Creative CM | 2.04 / 95.24 / 1.64 | — / — / — | 8.98 / 59.52 / -0.17 |
| 6 | Lucas Acosta Moreno | Primera Division / 2026 | Ball-Winner | 3.83 / 99.61 / 3.39 | 1.47 / 100.00 / 2.38 | 10.49 / 58.37 / 0.12 |
| 7 | Vladan Bubanja | Romania Superliga / 2026-2027 | Creative CM | 1.49 / 84.78 / 0.63 | — / — / — | 9.68 / 52.17 / -0.12 |
| 8 | Mady Camara | Stoiximan Super League / 2025-2026 | Holding MF | 1.20 / 54.55 / -0.08 | 0.11 / 29.55 / -0.67 | 7.19 / 40.00 / -0.44 |
| 9 | Mandaca | Brasileiro Serie B / 2026 | Creative CM | 3.20 / 100.00 / 4.12 | 0.37 / 90.20 / 0.70 | 8.17 / 37.50 / -0.34 |
| 10 | Silas Andersen | Allsvenskan / 2026 | Deep-Lying PM | 3.15 / 98.15 / 2.84 | — / — / — | 10.27 / 66.67 / 0.10 |
| 11 | Samy Olivier Chouchane | Ligue 2 / 2026-2027 | Advanced PM | 2.00 / 88.89 / 1.10 | — / — / — | 11.23 / 78.26 / 0.71 |
| 12 | Nikita Krivtsov | Premier League / 2025-2026 | Box-to-Box | 1.57 / 61.03 / -0.01 | 0.88 / 34.78 / -0.43 | 6.10 / 25.00 / -0.81 |
| 13 | Petros Mantalos | Stoiximan Super League / 2025-2026 | Advanced PM | 2.47 / 90.91 / 1.70 | 0.31 / 77.27 / 0.11 | 16.81 / 100.00 / 3.05 |
| 14 | Sebastian Berhalter | MLS / 2026 | Advanced PM | 0.74 / 39.50 / -0.45 | — / — / — | 13.99 / 94.12 / 1.79 |
| 15 | Nelson Ishiwatari | Jupiler Pro League / 2026-2027 | Ball-Winner | 1.60 / 80.00 / 0.80 | — / — / — | 8.27 / 37.14 / -0.52 |
| 16 | Antonis Siatounis | Serie B / 2026-2027 | Creative CM | 1.15 / 51.72 / -0.26 | — / — / — | 3.12 / 1.72 / -1.71 |
| 17 | Timi Max Elšnik | Super Lig / 2025-2026 | Advanced PM | 1.73 / 44.93 / -0.33 | 1.55 / 46.38 / -0.17 | 11.55 / 76.81 / 0.72 |
| 18 | Brandon Ndezi | Ligue 2 / 2026-2027 | Holding MF | 2.72 / 95.56 / 2.09 | — / — / — | 8.75 / 52.17 / -0.13 |
| 19 | Kartal Kayra Yılmaz | Turkish Super Lig / 2025-2026 | nan | 1.63 / 51.35 / -0.21 | 1.77 / 63.51 / 0.22 | 11.07 / 91.89 / 1.46 |

Formato celle: valore pAdj / percentile / z-score.

## Esclusioni e note sui nomi

Esclusi dal ranking i profili chiaramente fuori scala per costo/contesto o inseriti soprattutto come benchmark: Sergej Milinković-Savić, Lucas Paquetá, Scott McTominay, Rúben Neves, Hakan Çalhanoğlu e Frank Anguissa. Sono stati tolti anche Michel Araújo e Christoph Baumgartner, per evitare di occupare slot shortlist con profili di livello/costo difficilmente coerenti con il filtro di accessibilità.

## Note sui nomi e sui dati

Tutti i nomi richiesti hanno un record nel perimetro stagione/ruolo; Kartal Kayra Yılmaz è incluso con meno di 700 minuti e va letto con affidabilità ridotta.

- Per alcuni calciatori sono presenti più stagioni; per rendere il ranking una riga per giocatore è stata scelta la stagione con più minuti tra quelle nel perimetro. Una scheda multi-stagione potrà essere aggiunta come passaggio successivo per valutare andamento e stabilità.
- I nomi sono stati abbinati esattamente dopo normalizzazione degli accenti. In particolare “Ishitari” è stato interpretato come **Nelson Ishiwatari**; “Kartan Kara Yilmaz” come **Kartal Kayra Yılmaz**; “Chocev” come **Ivaylo Chochev**.
- Foot, disponibilità, contratto, costo e status di trasferimento non sono deducibili da questi dati. Devono essere verificati separatamente prima di una raccomandazione di mercato.

## Allegati dati

- [Ranking sintetico CSV](REPORT_BOX_TO_BOX_RANKING.csv)
- [Metriche complete CSV](REPORT_BOX_TO_BOX_METRICHE_COMPLETE.csv)
