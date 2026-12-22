# Scouting punte — ricerca per similarità ai benchmark

**Benchmark:** Abdallah Sima, Cryzan, Friday Etim e Gabriel Fernández (Cruz Azul). La ricerca usa il loro profilo composito possession-adjusted e cerca attaccanti centrali con metriche simili in tutte le leghe coperte dal dataset.

## Metodo

- Campione candidati: bucket FW, stagioni 2024–25/2025–26/2026–27 e 2024/25/26, almeno 700 minuti. Per ogni candidato si seleziona il record con più minuti nel perimetro; il ranking resta una riga per giocatore.
- Metriche z-standardizzate dentro ruolo FW + campionato + stagione, con stessa correzione di possesso del dossier precedente. I benchmark sono mediati come profili z; le distanze misurano somiglianza del profilo relativo alla lega, non livello assoluto.
- La somiglianza considera 30% duello/link-up, 25% area/testa, 45% xG/conversione; un indice più alto indica profilo più vicino al benchmark composito. È un indice tecnico di similarità, non percentuale di probabilità o valutazione di qualità.
- Percentili restano locali al proprio campionato/stagione/ruolo; per questo non sono usati direttamente per ordinare tra leghe. Lo z-score è la base del confronto. Disponibilità e costo non sono ancora filtrati.

## Ranking di similarità — candidati aggiuntivi

| # | Giocatore | Squadra / campionato | Stagione | Min | Cluster | Similarità | Duello/link-up z | Area/testa z | xG/conversione z |
|---:|---|---|---|---:|---|---:|---:|---:|---:|
| 1 | Jean-Paul N'djoli | Heracles Almelo / Keuken Kampioen Divisie | 2026-2027 | 1767 | Advanced Forward | **83.9** | 0.46 | 0.77 | 0.85 |
| 2 | Cedric Itten | Fortuna Düsseldorf / 2.Bundesliga | 2025-2026 | 2866 | Poacher | **83.6** | 0.11 | 1.18 | 0.39 |
| 3 | Raúl García | CA Osasuna / La Liga | 2025-2026 | 1138 | Advanced Forward | **83.5** | 0.08 | 0.84 | 0.65 |
| 4 | Sergiu Florin Bus | Hermannstadt / Romania Superliga | 2025-2026 | 1558 | Advanced Forward | **83.2** | 0.22 | 0.73 | 0.80 |
| 5 | Sebastian Gronning Andersen | Hertha BSC / 2.Bundesliga | 2026-2027 | 970 | Advanced Forward | **81.0** | 0.13 | 0.83 | 0.79 |
| 6 | Fabio Abiuso | Carrarese Calcio 1908 / Serie B | 2025-2026 | 2890 | Poacher | **80.8** | 0.17 | 0.57 | 0.41 |
| 7 | Francisco David Fydriszewski | Independiente Medellin / Primera A | 2025 | 3172 | Poacher | **80.6** | 0.42 | 0.62 | 0.37 |
| 8 | Jaime Moreno | KuPS / Veikkausliiga | 2026 | 1886 | Advanced Forward | **80.5** | 0.17 | 0.80 | 0.80 |
| 9 | Bruno Rodrigues Mota | Anyang / K1 League | 2025 | 2940 | Target Forward | **80.4** | 0.20 | 1.16 | 0.39 |
| 10 | Carlos Fernández | CD Mirandés / Segunda Division | 2025-2026 | 2768 | Poacher | **80.3** | 0.51 | 0.45 | 0.67 |
| 11 | Jong-Min Kim | Chungnam Asan FC / K2 League | 2026 | 1836 | Poacher | **80.0** | 0.16 | 1.12 | 0.75 |
| 12 | Angel Baltazar Sepulveda Sanchez | CD Cruz Azul / Liga MX | 2025-2026 | 1909 | Advanced Forward | **79.9** | 0.85 | 0.91 | 0.78 |
| 13 | Ho-Jae Lee | Pohang Steelers / K1 League | 2025 | 2979 | Poacher | **79.8** | -0.05 | 0.63 | 0.25 |
| 14 | Chermiti | Rangers FC / Scottish Premier League | 2025-2026 | 2134 | Advanced Forward | **79.7** | 0.30 | 0.38 | 0.82 |
| 15 | Ahmed Hadhri | Jeunesse Sportive Omrane / Tunisia Ligue 1 | 2024-2025 | 1711 | Target Forward | **79.5** | 0.19 | 0.36 | 0.38 |
| 16 | Raul Jimenez | Fulham / Premier League | 2024-2025 | 2672 | Advanced Forward | **79.2** | 0.34 | 0.72 | 0.17 |
| 17 | Aqtay Abdallah | Enppi SC / Egyptian Premier League | 2025-2026 | 795 | Target Forward | **78.9** | 0.33 | 0.36 | 0.56 |
| 18 | Gabriel Santos | Cheongju / K2 League | 2025 | 2475 | Link-Up Forward | **78.9** | 0.28 | 0.28 | 0.07 |
| 19 | Samuel Oluwabukunmi Adeniran | LASK / Austria Bundesliga | 2025-2026 | 2173 | Advanced Forward | **78.8** | 0.29 | 0.87 | 0.53 |
| 20 | Ho-Min Park | Incheon United / K2 League | 2025 | 879 | Poacher | **78.8** | -0.00 | 0.85 | 0.66 |
| 21 | Agustin Alvarez Martinez | AC Monza / Serie B | 2025-2026 | 983 | Advanced Forward | **78.8** | 0.57 | 0.44 | 0.09 |
| 22 | Tim Kleindienst | Borussia M'gladbach / Bundesliga | 2024-2025 | 2920 | Target Forward | **78.7** | 0.36 | 0.60 | 0.34 |
| 23 | Igor Matanovic | SC Freiburg / Bundesliga | 2025-2026 | 1756 | Poacher | **78.5** | 0.08 | 0.31 | 0.47 |
| 24 | Roger Martínez | Al-Taawoun FC / Saudi Pro League | 2025-2026 | 2978 | Advanced Forward | **78.4** | 0.38 | 0.19 | 0.53 |
| 25 | Mathias Kvistgaarden | Norwich City / Championship | 2025-2026 | 1280 | Poacher | **78.0** | -0.12 | 0.37 | 0.30 |

## Lettura rapida

La tabella ordina i profili più simili al quartetto per combinazione di contatto, connessione e pericolosità in area. I nomi delle leghe minori sono candidati di screening, non raccomandazioni: prima di shortlist finale, vanno controllati video, status contrattuale, costo, piede, altezza e disponibilità. Un benchmark può avere tratti peculiari; in particolare il risultato aggregato non significa che ciascun nuovo nome replichi tutti e quattro i profili contemporaneamente.

## Metriche complete

Il CSV allegato contiene per tutti i 25 candidati tutte le metriche: valore per 90 possession-adjusted, percentile locale e z-score.

- [Ranking similarità CSV](REPORT_PUNTE_SIMILARITA_RANKING.csv)
- [Metriche complete CSV](REPORT_PUNTE_SIMILARITA_METRICHE.csv)

### Definizione delle famiglie metriche

- **Duello/link-up:** duelli aerei e offensivi, riuscita, passaggi, ricezioni, passaggi per tiro, key pass e progressivi.
- **Area/testa:** azioni in area, tiri dall’area, headers, headers in porta, precisione dei colpi di testa, gol di testa.
- **xG/conversione:** xG, gol, xG conversion, xG+xA e assist.
