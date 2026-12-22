# Shortlist esterni alti giovani — report staff

**Selezione chiusa:** Taroi, Nana, Marchant, Helyeker, Jandry Gómez, Şimşek, Villalba e Herrera Pérez. Per confronto e ranking non sono stati aggiunti altri nomi.

## Metodo

- Fonte: dataset arricchito con cluster del progetto. Ogni giocatore è valutato nella stagione qui indicata; ruolo W, con posizioni di fascia `RW/RM/RAM/LW/LM/LAM` secondo la classificazione del dato.
- Metriche di volume per 90 possession-adjusted con la formula dell’app (sigmoid k=8, gamma=0,35): volumi difensivi/off-ball corretti verso l’alto quando la squadra ha più possesso, volumi on-ball corretti in senso opposto. Percentuali di riuscita non corrette.
- Percentili e z-score: confronto solo con gli esterni W della stessa lega e stagione, con gruppo di riferimento ≥700 minuti. I percentili non sono confrontabili direttamente tra leghe; la classifica usa score composito di z-score.
- Indici e pesi: 35% uno contro uno, 25% creazione, 20% lavoro difensivo, 20% minaccia. Il ranking serve a organizzare la revisione video, non è una valutazione definitiva.
- I minuti del giocatore sono distinti dalla soglia del gruppo di riferimento. Se sotto 700, o se la posizione del record non è chiaramente da esterno alto, la lettura è più incerta.

## Ranking shortlist

| # | Giocatore | Club / lega / stagione | Pos. | Nascita | Min | Cluster | 1v1 z | Creazione z | Lavoro z | Minaccia z | Score z |
|---:|---|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | Rodrigo Villalba | Club Libertad Asunción / Division Profesional / 2026 | RM | 2006.0 | 1212 | Two-Way Winger | 1.21 | 0.93 | 0.45 | 0.70 | **0.89** |
| 2 | Helieyker Jose Guzman Alvis | Once Caldas / Primera A / 2026 | RAM | 2006.0 | 693 | Wide Forward | 1.51 | 0.10 | 1.15 | 0.01 | **0.79** |
| 3 | Saúl David Herrera Pérez | Monagas / Liga Futve / 2026 | RM | 2008.0 | 551 | nan | 0.69 | -0.39 | 2.77 | 0.03 | **0.70** |
| 4 | Mevlüt Şimşek | Antalyaspor / 1. Lig / 2026-2027 | RAM | 2007.0 | 966 | Carrying Winger | 1.15 | -0.14 | 1.10 | -0.03 | **0.58** |
| 5 | Denis Alberto Ionuț Țăroi | UTA Arad / Romania Superliga / 2026-2027 | RAM | 2008.0 | 674 | Two-Way Winger | 1.00 | 0.55 | 0.21 | 0.06 | **0.54** |
| 6 | Francisco Javier Marchant Madrid | Colo Colo / Primera Division / 2025 | RAM | 2006.0 | 674 | Wide Forward | 0.36 | -0.04 | -0.53 | 0.37 | **0.08** |
| 7 | Brandon Nana | Metlaoui / Tunisia Ligue 1 / 2026-2027 | RAM | 2007.0 | 907 | Two-Way Winger | 0.25 | 0.31 | -0.68 | -0.24 | **-0.02** |
| 8 | Jandry Eugenio Gómez Cuero | Barcelona SC / Liga Pro / 2026 | RAM | 2006.0 | 713 | Defensive Wide MF | 0.16 | -1.20 | 1.20 | -0.47 | **-0.10** |

## Uno contro uno

| Giocatore | Campionato / stagione | Pos. | Dribbles | Dribbles successful, % | Dribbling in the final third | Dribbling in the final third successful, % | Attacking challenges won, % |
|---|---|---|---:|---:|---:|---:|---:|
| Rodrigo Villalba | Division Profesional / 2026 | RM | 4.33 / 94.3 / 1.35 | 0.52 / 98.1 / 1.58 | 2.95 / 96.2 / 1.75 | 0.51 / 90.6 / 1.15 | 0.44 / 62.3 / 0.24 |
| Helieyker Jose Guzman Alvis | Primera A / 2026 | RAM | 1.73 / 39.7 / -0.36 | 0.64 / 100.0 / 2.52 | 1.24 / 54.8 / 0.11 | 0.60 / 97.3 / 1.77 | 0.66 / 100.0 / 3.53 |
| Saúl David Herrera Pérez | Liga Futve / 2026 | RM | 3.72 / 87.5 / 1.14 | 0.55 / 81.2 / 0.72 | 1.69 / 65.6 / 0.27 | 0.40 / 53.1 / -0.08 | 0.53 / 93.8 / 1.42 |
| Mevlüt Şimşek | 1. Lig / 2026-2027 | RAM | 6.88 / 92.9 / 1.24 | 0.68 / 90.5 / 1.29 | 2.96 / 73.8 / 0.39 | 0.74 / 95.2 / 1.53 | 0.53 / 90.5 / 1.29 |
| Denis Alberto Ionuț Țăroi | Romania Superliga / 2026-2027 | RAM | 3.68 / 68.2 / 0.50 | 0.56 / 95.5 / 1.38 | 1.77 / 68.2 / 0.10 | 0.62 / 95.5 / 1.51 | 0.54 / 86.4 / 1.51 |
| Francisco Javier Marchant Madrid | Primera Division / 2025 | RAM | 4.69 / 92.4 / 1.21 | 0.38 / 31.1 / -0.50 | 2.81 / 89.4 / 1.44 | 0.46 / 65.9 / 0.40 | 0.38 / 23.5 / -0.74 |
| Brandon Nana | Tunisia Ligue 1 / 2026-2027 | RAM | 4.80 / 77.8 / 0.59 | 0.45 / 33.3 / -0.43 | 2.95 / 77.8 / 0.75 | 0.33 / 33.3 / -0.50 | 0.44 / 77.8 / 0.85 |
| Jandry Eugenio Gómez Cuero | Liga Pro / 2026 | RAM | 1.95 / 42.1 / -0.17 | 0.44 / 50.9 / 0.11 | 1.22 / 63.2 / 0.26 | 0.50 / 82.5 / 0.80 | 0.41 / 40.4 / -0.22 |

Celle: valore pAdj per 90 / percentile locale / z-score locale.

## Creazione

| Giocatore | Campionato / stagione | Pos. | Crosses | Crosses accurate | Key passes | Chances created | Passes into the penalty box | xA |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Rodrigo Villalba | Division Profesional / 2026 | RM | 2.47 / 75.5 / 0.60 | 0.55 / 84.6 / 0.99 | 1.24 / 90.6 / 1.31 | 1.38 / 88.7 / 1.05 | 3.71 / 83.0 / 0.68 | — / — / — |
| Helieyker Jose Guzman Alvis | Primera A / 2026 | RAM | 1.36 / 53.4 / -0.01 | 0.12 / 19.7 / -0.89 | 0.99 / 82.2 / 0.75 | 1.11 / 74.0 / 0.49 | 2.72 / 61.6 / 0.16 | — / — / — |
| Saúl David Herrera Pérez | Liga Futve / 2026 | RM | 0.85 / 12.5 / -1.11 | 0.17 / 26.7 / -0.69 | 0.67 / 62.5 / 0.06 | 1.02 / 71.9 / 0.28 | 1.69 / 37.5 / -0.50 | — / — / — |
| Mevlüt Şimşek | 1. Lig / 2026-2027 | RAM | 2.18 / 71.4 / 0.31 | 0.61 / 80.5 / 0.43 | 0.87 / 38.1 / -0.39 | 0.70 / 33.3 / -0.45 | 2.44 / 26.2 / -0.61 | — / — / — |
| Denis Alberto Ionuț Țăroi | Romania Superliga / 2026-2027 | RAM | 2.59 / 77.3 / 0.72 | 0.28 / 45.0 / -0.29 | 1.09 / 95.5 / 1.25 | 1.37 / 90.9 / 1.30 | 2.04 / 54.5 / -0.22 | — / — / — |
| Francisco Javier Marchant Madrid | Primera Division / 2025 | RAM | 1.64 / 43.2 / -0.31 | 0.11 / 8.1 / -1.12 | 0.47 / 47.7 / -0.24 | 1.29 / 93.9 / 1.78 | 2.00 / 49.2 / -0.30 | — / — / — |
| Brandon Nana | Tunisia Ligue 1 / 2026-2027 | RAM | 1.97 / 77.8 / 0.38 | 0.55 / 88.9 / 0.86 | 1.20 / 66.7 / 0.46 | 0.76 / 44.4 / -0.16 | 4.25 / 66.7 / -0.02 | — / — / — |
| Jandry Eugenio Gómez Cuero | Liga Pro / 2026 | RAM | 0.85 / 12.3 / -0.98 | 0.13 / 14.8 / -1.00 | 0.13 / 5.3 / -1.55 | 0.24 / 3.5 / -1.68 | 1.59 / 26.3 / -0.81 | — / — / — |

Celle: valore pAdj per 90 / percentile locale / z-score locale.

## Lavoro

| Giocatore | Campionato / stagione | Pos. | Defensive challenges | Defensive challenges won, % | Tackles | Interceptions | Ball recoveries | Ball recoveries in opponent's half |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Rodrigo Villalba | Division Profesional / 2026 | RM | 6.06 / 100.0 / 2.32 | 0.39 / 54.7 / -0.06 | 1.75 / 71.7 / 0.71 | 1.12 / 26.4 / -0.72 | 2.63 / 71.7 / 0.24 | 1.12 / 69.8 / 0.24 |
| Helieyker Jose Guzman Alvis | Primera A / 2026 | RAM | 3.96 / 95.9 / 1.78 | 0.62 / 100.0 / 2.12 | 1.36 / 89.0 / 1.38 | 1.09 / 61.6 / 0.12 | 2.59 / 80.8 / 0.77 | 1.23 / 82.2 / 0.73 |
| Saúl David Herrera Pérez | Liga Futve / 2026 | RM | 6.14 / 100.0 / 4.10 | 0.67 / 100.0 / 2.90 | 2.36 / 100.0 / 3.11 | 1.57 / 93.8 / 1.78 | 2.99 / 100.0 / 2.38 | 1.42 / 100.0 / 2.35 |
| Mevlüt Şimşek | 1. Lig / 2026-2027 | RAM | 6.85 / 92.9 / 1.60 | 0.48 / 81.0 / 0.85 | 4.37 / 92.9 / 1.69 | 3.38 / 88.1 / 1.08 | 2.48 / 85.7 / 0.74 | 0.99 / 81.0 / 0.65 |
| Denis Alberto Ionuț Țăroi | Romania Superliga / 2026-2027 | RAM | 5.63 / 90.9 / 2.04 | 0.33 / 22.7 / -0.79 | 2.23 / 95.5 / 1.71 | 1.31 / 54.5 / -0.01 | 1.57 / 31.8 / -0.71 | 0.52 / 18.2 / -1.02 |
| Francisco Javier Marchant Madrid | Primera Division / 2025 | RAM | 3.74 / 40.9 / -0.30 | 0.24 / 5.3 / -1.56 | 1.50 / 60.6 / 0.14 | 0.59 / 3.8 / -1.57 | 2.24 / 57.6 / 0.12 | 0.90 / 50.0 / 0.01 |
| Brandon Nana | Tunisia Ligue 1 / 2026-2027 | RAM | 4.74 / 55.6 / -0.53 | 0.49 / 77.8 / 0.75 | 1.87 / 11.1 / -0.90 | 1.43 / 11.1 / -1.17 | 1.34 / 22.2 / -0.87 | 0.45 / 11.1 / -1.35 |
| Jandry Eugenio Gómez Cuero | Liga Pro / 2026 | RAM | 4.04 / 87.7 / 1.17 | 0.61 / 100.0 / 2.25 | 1.56 / 86.0 / 0.92 | 1.18 / 63.2 / 0.19 | 2.60 / 78.9 / 0.89 | 1.30 / 94.7 / 1.77 |

Celle: valore pAdj per 90 / percentile locale / z-score locale.

## Minaccia

| Giocatore | Campionato / stagione | Pos. | Goals | xG (expected goals) | Actions in opponent's box | Shots | Passes for a shot |
|---|---|---|---:|---:|---:|---:|---:|
| Rodrigo Villalba | Division Profesional / 2026 | RM | 0.20 / 73.9 / 0.33 | 0.20 / 79.2 / 0.50 | 3.37 / 84.6 / 1.18 | 2.06 / 81.1 / 0.70 | 0.90 / 76.9 / 0.80 |
| Helieyker Jose Guzman Alvis | Primera A / 2026 | RAM | 0.12 / 32.8 / -0.58 | 0.16 / 58.9 / 0.08 | 2.23 / 45.2 / -0.18 | 2.35 / 78.1 / 0.98 | 0.49 / 40.3 / -0.25 |
| Saúl David Herrera Pérez | Liga Futve / 2026 | RM | — / — / — | 0.18 / 50.0 / -0.04 | 2.54 / 56.2 / -0.00 | 1.69 / 34.4 / -0.49 | 0.85 / 75.0 / 0.64 |
| Mevlüt Şimşek | 1. Lig / 2026-2027 | RAM | 0.26 / 75.0 / 0.36 | 0.24 / 66.7 / 0.45 | 4.01 / 42.9 / -0.20 | 2.00 / 66.7 / 0.51 | 0.52 / 9.5 / -1.27 |
| Denis Alberto Ionuț Țăroi | Romania Superliga / 2026-2027 | RAM | 0.13 / 26.3 / -0.79 | 0.16 / 22.7 / -0.57 | 3.13 / 59.1 / 0.23 | 1.37 / 22.7 / -1.02 | 1.37 / 100.0 / 2.45 |
| Francisco Javier Marchant Madrid | Primera Division / 2025 | RAM | 0.11 / 37.5 / -0.51 | 0.18 / 66.7 / 0.36 | 3.40 / 87.9 / 1.11 | 2.11 / 75.0 / 0.80 | 0.59 / 57.3 / 0.07 |
| Brandon Nana | Tunisia Ligue 1 / 2026-2027 | RAM | 0.11 / 37.5 / -0.81 | 0.13 / 44.4 / -0.51 | 6.22 / 88.9 / 1.15 | 0.98 / 22.2 / -1.05 | 0.87 / 44.4 / 0.03 |
| Jandry Eugenio Gómez Cuero | Liga Pro / 2026 | RAM | 0.24 / 73.1 / 0.33 | 0.11 / 21.1 / -0.80 | 2.08 / 36.8 / -0.38 | 2.08 / 57.9 / -0.01 | 0.24 / 3.5 / -1.48 |

Celle: valore pAdj per 90 / percentile locale / z-score locale.

## Note per il match analyst

- **Taroi:** RAM in 2026–27 ma 674 minuti; il campione è sotto la soglia riferimento di 700 e richiede cautela.
- **Marchant:** nel 2025 è classificato RAM con 674 minuti; l’anno seguente il dataset lo assegna a LWB, quindi confermare ruolo e ampiezza in video.
- **Helyeker Guzmán:** 693 minuti; sotto soglia, profilo da osservazione esplorativa.
- **Herrera Pérez:** 551 minuti e record `RM`, ma la fonte di campionato lo descrive come esterno; contributo al recupero da validare con video.
- **Jandry Gómez:** incluso come Jandry Eugenio Gómez Cuero del Barcelona SC, confermato dall’utente; 713 minuti nel record 2026.
- Rivedere ricezioni e partenze in ampiezza, frequenza e successo dell’1v1 nel terzo finale, cross/cutback, pressione dopo perdita, rientro e contributo alla difesa del lato debole.
- Il report non considera ancora disponibilità, contratto, costo o status dei diritti.

## CSV

- [Ranking](REPORT_ESTerni_GIOVANI_RANKING.csv)
- [Metriche complete](REPORT_ESTerni_GIOVANI_METRICHE.csv)
