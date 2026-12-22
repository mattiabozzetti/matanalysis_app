# Centrali — shortlist per similarità a Wesley Hoedt 2025–26

**Brief:** difensore centrale destro complementare a Diallo, capace di costruire e giocare lungo, reggere i duelli e difendere l’area. La shortlist include gli otto profili già selezionati.

## Metodo

- Benchmark: Wesley Hoedt, Al-Shabab, Saudi Pro League 2025–26, LCB, 3.207 minuti nel dataset. I candidati sono confrontati con lui tramite profili z-score per metrica, calcolati nel proprio ruolo CB, campionato e stagione.
- Metriche di volume per 90 possession-adjusted con la formula dell’app (sigmoid k=8, gamma=0,35); percentuali non corrette. Errori e palle perse sono orientati al contrario, così z alto significa meno errori/perdite.
- Famiglie e pesi: costruzione/lanci 40%, duelli 35%, difesa/affidabilità 25%. Similarità 0–100 è una trasformazione della distanza ponderata tra firme z-score; non è probabilità né valore assoluto.
- Percentili restano locali al proprio campionato/stagione/ruolo e non vanno confrontati direttamente tra leghe. Lo score e la similarità usano z-score. I CSV riportano tutte le metriche come pAdj / percentile locale / z-score.

## Ranking shortlist

| # | Giocatore | Club / lega / stagione | Ruolo | Min | Cluster | Costruzione z | Duelli z | Difesa z | Score z | Similarità Hoedt |
|---:|---|---|---|---:|---|---:|---:|---:|---:|---:|
| 1 | Maksim Osipenko | Dynamo Moscow / Premier League / 2025-2026 | RCB | 2059 | Stopper | 1.21 | 0.96 | 0.27 | 0.89 | **74.4** |
| 2 | Mohamed Firas Ghouma | Zarzis / Tunisia Ligue 1 / 2025-2026 | RCB | 1486 | Stopper | 1.37 | 0.39 | 0.85 | 0.90 | **73.7** |
| 3 | Vicktor Melekhin | Rostov / Premier League / 2025-2026 | RCB | 2594 | Stopper | 0.76 | 1.00 | 0.63 | 0.81 | **69.8** |
| 4 | Tomáš Holeš | SK Slavia Prague / Fortuna League / 2025-2026 | RCB | 2285 | Ball-Playing CB | 0.93 | 1.22 | 1.37 | 1.14 | **69.0** |
| 5 | Timo Letschert | Chengdu Rongcheng / CSL / 2025 | RCB | 2744 | Ball-Playing CB | 1.30 | 0.89 | 0.93 | 1.06 | **68.6** |
| 6 | Danilo Pereira | Al-Ittihad Club / Saudi Pro League / 2025-2026 | RCB | 3088 | Ball-Playing CB | 1.35 | 0.65 | 0.37 | 0.86 | **68.5** |
| 7 | Haruya Fujii | Nagoya Grampus / J1 League / 2026 | CB | 1300 | Ball-Playing CB | 1.27 | 1.26 | 0.96 | 1.19 | **64.7** |
| 8 | Edvin Kurtulus | Ludogorets Razgrad / First League / 2026-2027 | RCB | 1023 | Stopper | 0.73 | -0.35 | 0.24 | 0.23 | **63.1** |

## Metriche — costruzione

| Giocatore | Campionato / stagione | Cluster | Progressive passes | Progressive passes accurate, % | Long passes | Long passes accurate, % | Super long passes | Super long passes accurate, % |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Maksim Osipenko | Premier League / 2025-2026 | Stopper | 15.69 / 96.99 / 2.18 | 0.70 / 69.92 / 0.55 | 5.08 / 95.49 / 1.91 | 0.64 / 85.71 / 1.10 | 0.82 / 74.80 / 0.46 | 0.65 / 82.68 / 1.08 |
| Mohamed Firas Ghouma | Tunisia Ligue 1 / 2025-2026 | Stopper | 13.78 / 100.00 / 2.56 | 0.61 / 58.18 / 0.16 | 8.59 / 98.18 / 2.77 | 0.53 / 43.64 / -0.12 | 2.93 / 96.23 / 2.69 | 0.51 / 60.38 / 0.18 |
| Vicktor Melekhin | Premier League / 2025-2026 | Stopper | 13.96 / 92.48 / 1.54 | 0.60 / 27.82 / -0.69 | 4.64 / 92.48 / 1.56 | 0.65 / 87.97 / 1.17 | 0.81 / 74.02 / 0.43 | 0.52 / 73.23 / 0.55 |
| Tomáš Holeš | Fortuna League / 2025-2026 | Ball-Playing CB | 13.99 / 98.53 / 1.91 | 0.62 / 63.24 / 0.27 | 4.89 / 95.59 / 1.56 | 0.41 / 63.24 / 0.30 | 1.11 / 85.29 / 0.86 | 0.35 / 79.41 / 0.67 |
| Timo Letschert | CSL / 2025 | Ball-Playing CB | 14.32 / 98.21 / 1.73 | 0.74 / 87.50 / 1.07 | 4.70 / 92.86 / 1.57 | 0.66 / 96.43 / 1.68 | 0.75 / 85.45 / 0.93 | 0.60 / 80.00 / 0.85 |
| Danilo Pereira | Saudi Pro League / 2025-2026 | Ball-Playing CB | 15.05 / 98.53 / 2.43 | 0.84 / 95.59 / 1.86 | 3.11 / 64.71 / 0.31 | 0.73 / 98.53 / 1.90 | 0.94 / 74.63 / 0.47 | 0.71 / 92.54 / 1.12 |
| Haruya Fujii | J1 League / 2026 | Ball-Playing CB | 18.97 / 96.72 / 2.15 | 0.58 / 40.98 / -0.29 | 6.22 / 98.36 / 2.44 | 0.38 / 52.46 / 0.07 | 2.07 / 98.36 / 2.94 | 0.42 / 68.85 / 0.31 |
| Edvin Kurtulus | First League / 2026-2027 | Stopper | 11.99 / 75.76 / 0.57 | 0.75 / 78.79 / 0.77 | 4.05 / 69.70 / 0.49 | 0.65 / 90.91 / 1.23 | 1.59 / 87.50 / 1.28 | 0.45 / 43.75 / 0.03 |

Celle: valore per 90 possession-adjusted / percentile / z-score. Per errori e palle perse, il percentile è invertito e valore/z sono orientati per rendere alto = meglio.

## Metriche — duelli

| Giocatore | Campionato / stagione | Cluster | Defensive challenges | Defensive challenges won, % | Air challenges | Air challenges won, % |
|---|---|---|---:|---:|---:|---:|
| Maksim Osipenko | Premier League / 2025-2026 | Stopper | 9.28 / 64.66 / 0.54 | 0.72 / 93.98 / 1.48 | 6.60 / 82.71 / 0.93 | 0.69 / 80.45 / 0.88 |
| Mohamed Firas Ghouma | Tunisia Ligue 1 / 2025-2026 | Stopper | 8.91 / 69.09 / 0.45 | 0.70 / 69.09 / 0.52 | 4.12 / 63.64 / 0.10 | 0.72 / 61.82 / 0.51 |
| Vicktor Melekhin | Premier League / 2025-2026 | Stopper | 10.06 / 75.19 / 0.77 | 0.70 / 88.72 / 1.14 | 6.16 / 74.44 / 0.68 | 0.73 / 94.74 / 1.38 |
| Tomáš Holeš | Fortuna League / 2025-2026 | Ball-Playing CB | 5.91 / 83.82 / 0.87 | 0.70 / 97.06 / 1.75 | 5.10 / 79.41 / 0.81 | 0.70 / 97.06 / 1.46 |
| Timo Letschert | CSL / 2025 | Ball-Playing CB | 6.99 / 89.29 / 1.15 | 0.68 / 89.29 / 0.96 | 4.30 / 67.86 / 0.38 | 0.71 / 91.07 / 1.06 |
| Danilo Pereira | Saudi Pro League / 2025-2026 | Ball-Playing CB | 5.60 / 25.00 / -0.70 | 0.74 / 95.59 / 1.57 | 2.93 / 61.76 / 0.25 | 0.77 / 94.12 / 1.48 |
| Haruya Fujii | J1 League / 2026 | Ball-Playing CB | 7.87 / 96.72 / 2.06 | 0.65 / 86.89 / 0.90 | 5.44 / 85.25 / 0.89 | 0.72 / 88.52 / 1.20 |
| Edvin Kurtulus | First League / 2026-2027 | Stopper | 8.69 / 48.48 / -0.33 | 0.62 / 45.45 / -0.33 | 3.38 / 24.24 / -0.69 | 0.66 / 45.45 / -0.06 |

Celle: valore per 90 possession-adjusted / percentile / z-score. Per errori e palle perse, il percentile è invertito e valore/z sono orientati per rendere alto = meglio.

## Metriche — difesa/affidabilità

| Giocatore | Campionato / stagione | Cluster | Interceptions | Tackles | Ball recoveries | Lost balls in own half | Mistakes leading to goals |
|---|---|---|---:|---:|---:|---:|---:|
| Maksim Osipenko | Premier League / 2025-2026 | Stopper | 7.84 / 87.97 / 1.29 | 1.38 / 43.61 / -0.33 | 7.75 / 88.72 / 1.21 | -1.15 / 12.78 / -0.99 | -0.25 / 51.61 / 0.16 |
| Mohamed Firas Ghouma | Tunisia Ligue 1 / 2025-2026 | Stopper | 9.28 / 100.00 / 2.86 | 1.72 / 52.73 / -0.28 | 6.94 / 78.18 / 0.70 | -0.78 / 54.55 / 0.21 | -0.12 / 73.58 / 0.77 |
| Vicktor Melekhin | Premier League / 2025-2026 | Stopper | 7.77 / 84.21 / 1.26 | 2.60 / 87.97 / 1.21 | 6.80 / 74.44 / 0.58 | -0.88 / 48.12 / -0.07 | -0.24 / 53.23 / 0.18 |
| Tomáš Holeš | Fortuna League / 2025-2026 | Ball-Playing CB | 2.87 / 86.76 / 1.12 | 1.37 / 80.88 / 0.92 | 8.22 / 98.53 / 1.99 | -0.43 / 95.59 / 1.46 | — / — / — |
| Timo Letschert | CSL / 2025 | Ball-Playing CB | 3.52 / 75.00 / 0.37 | 1.78 / 75.00 / 0.58 | 8.02 / 96.43 / 1.95 | -0.36 / 89.29 / 1.10 | -0.06 / 71.43 / 0.65 |
| Danilo Pereira | Saudi Pro League / 2025-2026 | Ball-Playing CB | 7.20 / 83.82 / 0.95 | 1.23 / 13.24 / -1.03 | 6.05 / 64.71 / 0.26 | -0.41 / 86.76 / 1.12 | -0.27 / 64.71 / 0.53 |
| Haruya Fujii | J1 League / 2026 | Ball-Playing CB | 3.03 / 78.69 / 0.68 | 1.81 / 91.80 / 1.66 | 8.47 / 95.08 / 1.78 | -1.01 / 34.43 / -0.26 | — / — / — |
| Edvin Kurtulus | First League / 2026-2027 | Stopper | 7.04 / 30.30 / -0.36 | 1.83 / 39.39 / -0.46 | 8.30 / 81.82 / 0.70 | -0.63 / 78.79 / 0.69 | -0.16 / 67.74 / 0.61 |

Celle: valore per 90 possession-adjusted / percentile / z-score. Per errori e palle perse, il percentile è invertito e valore/z sono orientati per rendere alto = meglio.

## Note per visione e accessibilità

- **Danilo Pereira:** profilo di riferimento più simile e stessa lega del benchmark, ma è un centrale esperto con livello/ingaggio potenzialmente elevati; scadenza precedente riportata 2027 da riverificare.
- **Edvin Kurtulus:** profilo giovane con campione corrente 2026–27 di 1.023 minuti, interessante per costruzione e duelli; piede destro e contratto/valore da aggiornare.
- **Maksim Osipenko e Vicktor Melekhin:** profili russi con produzione di passaggi lunghi e duelli; controllare mercato, piede, trasferibilità e contesto competitivo.
- **Tomáš Holeš:** campione buono ma profilo più esperto; verificare piede e sostenibilità economica.
- **Timo Letschert, Haruya Fujii e Mohamed Firas Ghouma:** ampliano la ricerca fuori dai campionati europei principali; comparare il livello competitivo con il video e non con il percentile.
- Confermare piede, altezza, ingaggio, contratto, diritti e status di trasferimento con fonti aggiornate. Il ranking quantitativo non certifica acquistabilità.

## CSV

- [Ranking e similarità](REPORT_CENTRALI_HOEDT_RANKING.csv)
- [Metriche complete](REPORT_CENTRALI_HOEDT_METRICHE.csv)
