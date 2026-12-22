# Dossier scouting — punte da duello e link-up

**Brief:** attaccante centrale capace di reggere il duello, collegare il gioco e ribaltare il campo, con presenza in area, gioco aereo, volume xG e conversione. Per gli indici: 30% duello/link-up, 25% area/testa, 45% xG/conversione.

## Metodo

- Fonte: dataset arricchito con cluster del progetto. Ruolo di riferimento: FW; stagioni incluse 2025–26, 2026–27, 2025 e 2026. Percentili e z-score calcolati dentro lo stesso ruolo, campionato e stagione; niente confronto diretto dei percentili tra leghe.
- Volumi per 90 corretti per possesso con la formula dell’app (sigmoid k=8, gamma=0,35): duelli aerei/offensivi e headers come off-ball; passaggi, ricezioni, attività in area, tiri, gol, xG, xG+xA e assist come on-ball. Le percentuali e xG conversion sono non corrette.
- Indici compositi come media degli z-score delle metriche del gruppo; score finale = 30% duello/link-up + 25% area/testa + 45% xG/conversione. Un indice alto è un segnale per scouting, non una conclusione sul livello assoluto.
- Sima è rappresentato dalla stagione 2024–25 (1.358 minuti), perché nel campione 2026–27 ha 620 minuti; il ranking resta un confronto storico locale, e il dato attuale è da aggiornare. Etim è Friday Etim. Gabriel Fernández è Gabriel Matías Fernández Leites.

## Ranking

| # | Giocatore | Club / lega / stagione | Ruolo | Minuti | Cluster | Duello/link-up z | Area/testa z | xG/conversione z | Score z |
|---:|---|---|---|---:|---|---:|---:|---:|---:|
| 1 | Cryzan | Shandong TaiShan / CSL / 2026 | RCF | 2160 | Advanced Forward | 1.29 | 0.41 | 1.29 | **1.07** |
| 2 | Gabriel Matias Fernandez Leites | CD Cruz Azul / Liga MX / 2026-2027 | CF | 1212 | Advanced Forward | 0.29 | 1.80 | 0.44 | **0.73** |
| 3 | Etim | FC Midtjylland / Superliga / 2026-2027 | RCF | 1177 | Advanced Forward | 0.32 | 0.67 | 0.57 | **0.52** |
| 4 | Abdallah Sima | Stade Brestois 29 / Ligue 1 / 2024-2025 | LCF | 1358 | Poacher | 0.12 | 0.94 | 0.30 | **0.40** |

## Matrice metrica completa

Ogni cella indica **valore per 90 possession-adjusted / percentile locale / z-score locale**. Le percentuali di riuscita e xG conversion sono qualità e non ricevono correzione di possesso.

### Duello / link-up

| Giocatore | Campionato / stagione | Cluster | Air challenges | Air challenges won, % | Attacking challenges | Attacking challenges won, % | Passes | Passes accurate, % | Open passes received | Passes for a shot | Key passes | Progressive passes |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cryzan | CSL / 2026 | Advanced Forward | 2.68 / 32.26 / -0.68 | 0.52 / 77.42 / 0.77 | 12.04 / 100.00 / 2.27 | 0.55 / 87.10 / 1.00 | 40.11 / 100.00 / 3.19 | 0.76 / 61.29 / 0.42 | — / — / — | 1.22 / 90.32 / 1.73 | 1.01 / 93.33 / 1.39 | 5.89 / 90.32 / 1.48 |
| Gabriel Matias Fernandez Leites | Liga MX / 2026-2027 | Advanced Forward | 5.62 / 75.00 / 0.34 | 0.74 / 100.00 / 2.50 | 8.11 / 87.50 / 0.86 | 0.60 / 100.00 / 1.94 | 14.18 / 20.83 / -1.01 | 0.74 / 66.67 / 0.35 | — / — / — | 0.35 / 26.09 / -0.53 | 0.35 / 30.43 / -0.30 | 1.62 / 4.17 / -1.52 |
| Etim | Superliga / 2026-2027 | Advanced Forward | 5.45 / 64.71 / 0.36 | 0.57 / 94.12 / 1.14 | 10.58 / 100.00 / 1.62 | 0.51 / 76.47 / 0.50 | 17.91 / 58.82 / -0.29 | 0.62 / 17.65 / -1.43 | — / — / — | 0.89 / 64.71 / 0.30 | 0.59 / 64.71 / -0.09 | 4.67 / 82.35 / 0.77 |
| Abdallah Sima | Ligue 1 / 2024-2025 | Poacher | 5.87 / 85.42 / 1.09 | 0.46 / 79.17 / 0.78 | 9.42 / 66.67 / 0.28 | 0.45 / 75.00 / 0.48 | 21.84 / 66.67 / -0.04 | 0.73 / 35.42 / -0.52 | 18.44 / 62.50 / -0.15 | 0.47 / 37.50 / -0.58 | 0.54 / 47.92 / -0.12 | 3.00 / 60.42 / -0.07 |

### Area / testa

| Giocatore | Campionato / stagione | Cluster | Actions in opponent's box | Shots from the penalty area | Headers | Headers on target | Headers on target, % | Goals by head |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Cryzan | CSL / 2026 | Advanced Forward | 6.24 / 87.10 / 1.07 | 2.27 / 74.19 / 0.66 | 0.45 / 53.33 / -0.39 | 0.25 / 69.23 / 0.09 | 0.55 / 90.00 / 1.06 | 0.12 / 57.89 / -0.05 |
| Gabriel Matias Fernandez Leites | Liga MX / 2026-2027 | Advanced Forward | 6.84 / 100.00 / 2.44 | 3.81 / 100.00 / 2.43 | 1.80 / 100.00 / 2.65 | 0.70 / 100.00 / 2.64 | 0.39 / 66.67 / 0.48 | 0.14 / 75.00 / 0.16 |
| Etim | Superliga / 2026-2027 | Advanced Forward | 6.59 / 94.12 / 1.62 | 2.44 / 94.12 / 1.26 | 0.95 / 100.00 / 1.83 | 0.24 / 78.57 / 0.63 | 0.25 / 33.33 / -0.44 | 0.08 / 33.33 / -0.86 |
| Abdallah Sima | Ligue 1 / 2024-2025 | Poacher | 4.43 / 33.33 / -0.36 | 2.18 / 81.25 / 0.61 | 0.71 / 91.49 / 1.07 | 0.39 / 97.56 / 1.64 | 0.55 / 82.98 / 0.87 | 0.21 / 96.43 / 1.83 |

### xG / conversion

| Giocatore | Campionato / stagione | Cluster | xG (expected goals) | Goals | xGC (xG conversion) | xG + xA | Assists |
|---|---|---|---:|---:|---:|---:|---:|
| Cryzan | CSL / 2026 | Advanced Forward | 0.45 / 67.74 / 0.42 | 0.84 / 96.67 / 2.11 | — / — / — | — / — / — | 0.33 / 92.59 / 1.34 |
| Gabriel Matias Fernandez Leites | Liga MX / 2026-2027 | Advanced Forward | 0.71 / 91.67 / 1.58 | 0.64 / 87.50 / 1.06 | — / — / — | — / — / — | 0.07 / 5.88 / -1.33 |
| Etim | Superliga / 2026-2027 | Advanced Forward | 0.46 / 64.71 / 0.33 | 0.52 / 87.50 / 1.10 | — / — / — | — / — / — | 0.22 / 58.33 / 0.28 |
| Abdallah Sima | Ligue 1 / 2024-2025 | Poacher | 0.43 / 66.67 / 0.32 | 0.47 / 77.08 / 0.72 | 1.11 / 75.00 / 0.58 | 0.59 / 68.75 / 0.19 | 0.13 / 56.10 / -0.31 |

## Lettura e verifiche mercato

- **Abdallah Sima:** il club Lens lo descrive come attaccante destro; il campione selezionato qui è Brest 2024–25. Dato corrente 2026–27 sotto il minimo di 700 minuti in questo dataset. [Profilo Lens](https://www.rclens.fr/fr/equipe-premiere/effectif/joueurs/abdallah-sima)
- **Friday Etim:** il club Midtjylland conferma il suo rientro e un contratto fino all’estate 2029; il campione in report è 2026–27 e dunque non è una scadenza imminente. [FC Midtjylland](https://www.fcm.dk/nyheder/fc-midtjylland-koeber-friday-etim-i-fc-fredericia/)
- **Gabriel Fernández:** Cruz Azul evidenzia altezza, fisicità e gioco aereo; il contratto precedente scadeva a fine 2026; il presidente del club ha confermato il rinnovo fino al 2028, per cui non è una pista da considerare in scadenza. [Cruz Azul](https://cfcruzazul.com/jugadores/gabriel-fernandez/) · [Aggiornamento rinnovo](https://www.si.com/es-us/el-presidente-lo-confirma-gabriel-fernandez-extiende-su-contrato-con-cruz-azul)
- **Cryzan:** il dataset dà 2.160 minuti nel 2026 allo Shandong Taishan. Verificare situazione contrattuale, costo e disponibilità in Cina prima di avanzare.

L’analisi dei dati non sostituisce il video: studiare ricezione spalle alla porta, protezione palla, scarichi di prima, attacchi del primo palo, timing sul cross, frequenza/qualità dei duelli aerei e sostenibilità dello sforzo senza palla.

## Allegati CSV

- [Ranking](REPORT_PUNTE_RANKING.csv)
- [Metriche complete](REPORT_PUNTE_METRICHE_COMPLETE.csv)
