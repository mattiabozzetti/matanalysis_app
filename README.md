# Football Scouting Lab

Streamlit app for football player scouting. The first operational module is a **Football Manager / ScoutLab-style Player Card** for outfield players.

## What is included

- Repository-based data loading: no repeated manual upload in the app.
- **Processed dataset committed in the repo**: `data/processed/players_enriched.csv.gz`.
- Raw Excel datasets are **not committed**. They can be kept locally in `data/raw/` when you need to rebuild the processed file.
- Player Card with:
  - raw or possession-adjusted values;
  - non-linear sigmoid possession adjustment;
  - metric families: Final Product, Shooting, Creation, Receiving, Dribbling, Progression, Passing Accuracy, Active Defending, Duels, Ball Security;
  - percentile bars for every metric;
  - selectable percentile context: player league, Big Five, all leagues, custom leagues;
  - selectable role comparison bucket: CB, FB, MF, AM and W, FW;
  - role-weighted overall;
  - two bottom radar charts: Playing Style and Performance, both in percentile units.

## Repository structure

```text
football_scouting_streamlit_app/
├── app.py
├── pages/
│   └── 1_Player_Card.py
├── src/
│   ├── data_loader.py
│   ├── metric_catalog.py
│   ├── preprocessing.py
│   ├── scoring.py
│   └── ui.py
├── scripts/
│   └── build_processed_data.py
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   └── processed/
│       └── players_enriched.csv.gz
├── requirements.txt
└── .streamlit/config.toml
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Update the data later

Raw Excel files are ignored by Git so the repo stays light. To rebuild the processed dataset:

1. Put the new Excel files locally in `data/raw/` with these exact names:

```text
Players Dataset.xlsx
Team Dataset.xlsx
GK Dataset.xlsx
```

2. Run:

```bash
python scripts/build_processed_data.py
```

3. Commit only the updated processed file:

```text
data/processed/players_enriched.csv.gz
```

## Current preprocessing rules

- The Saudi `Al-Arabi SC` is normalized as `Al-Arabi SC Saudi` for the team-context join.
- Calendar-year seasons are accepted: if the player file has `2025-2026` and the team file has `2025`, the merge tries a fallback to the first year.
- `Meizhou Hakka` and `Changchun Yatai` are excluded from this first pipeline.
- GK players are not included in the first Player Card module. A GK-specific module will be added later.

## GitHub / Streamlit Cloud note

This version commits only the processed dataset, not the raw Excel files. This is better for GitHub and Streamlit Cloud. Use a private repository if the processed data are not meant to be public.

## Aggiornamento dataset dicembre 2026

Gli export per competizione in `Dataset da aggiornare/{Players,Goalkeepers,Teams p90}` sono stati importati con `scripts/update_midseason.py`, usando il contenuto dei file per distinguere giocatori e portieri. Le stagioni sono assegnate per paese: 2026 per i campionati a calendario e 2026-2027 per quelli a cavallo d'anno; gli export cileni marcati 2025 rimangono nel 2025. Lo script sostituisce le competizioni e stagioni presenti negli export e conserva le altre stagioni.

I cluster sono stati ricalcolati sullo storico aggiornato con `python scripts/02_build_style_clusters.py --fixed-k` e `python scripts/03_build_gk_style_clusters.py --fixed-k`: soglia minima rispettivamente 600 e 900 minuti. Gli identificativi sono nuovi e i nomi descrivono i profili osservati nelle metriche disponibili; non confrontarli direttamente con i vecchi cluster. I nomi e le descrizioni sono in `data/processed/style_cluster_labels.csv` e `data/processed/gk_style_cluster_labels.csv`.

Gli export `Teams p90` includono le statistiche squadra per 90 minuti e il possesso anche per Finlandia e Libia. Per integrarli nei dati già elaborati eseguire `python scripts/update_teams_per90.py`; le assegnazioni ai cluster non cambiano. I nuovi export giocatori e portieri non contengono più xA e alcune altre metriche: questi valori restano mancanti e le analisi che li richiedono sono parziali. I totali squadra non vengono dedotti dai valori per 90 minuti.

## Importazione 22 dicembre 2026

`scripts/update_december22.py` importa i 21 export del 22 dicembre in `data/raw`,
con stagioni confermate: Romania 2024-2025; Azerbaijan e Ligue 3 2025-2026 e
2026-2027; Uzbekistan 2025 e 2026. Gli export con meno minuti sono i più recenti.
Il manifest in `data/processed/december22_import_manifest.json` documenta ogni file.
L'importazione sostituisce esclusivamente le competizioni/stagioni ricevute,
ricalcola i cluster e riallinea gli ID per sovrapposizione con lo storico.
I nomi richiedono revisione dei nuovi profili dopo ogni ricalcolo: in questo
aggiornamento MF_C05 diventa Metronome Playmaker, GK_C04 Long-Kicking Goalkeeper
e GK_C05 Area Goalkeeper. Le assegnazioni storiche possono cambiare.
La successiva correzione Romania.zip sostituisce gli export romeni iniziali e risolve le cinque squadre senza contesto. Nessuna metrica assente viene ricostruita usando stagioni diverse.


## Correzione Romania

Eseguire `python3 scripts/update_december22.py --romania-zip /percorso/Romania.zip`.
Le cartelle `Romania 23-24`, `Romania 24-25` e `Romania 25-26` sono la fonte
autorevole per le stagioni 2023-2024, 2024-2025 e 2025-2026. La stagione
2026-2027 resta invariata nelle statistiche. I nove file sono conservati in
`data/raw/romania_corrected`; il manifest è
`data/processed/romania_corrected_import_manifest.json`.
Il vecchio export giocatori attribuito al 2024-2025 era del 2025-2026.
Gli export corretti consentono di collegare tutte le righe individuali alle
squadre della medesima stagione. Il ricalcolo dei cluster può modificare anche
le assegnazioni di giocatori delle altre competizioni.

### Superettan 2025 e 2026

Per aggiornare i dati Wyscout eseguire `python scripts/import_superettan.py ~/Downloads` con i CSV `Superettan_2025.csv`, `Superettan_2026.csv` e gli export estesi `Search results-2.xlsx` (2025) e `Search results.xlsx` (2026). Lo script aggiorna i dataset principali e rigenera i cluster a K fisso con riallineamento delle etichette per sovrapposizione storica.

Soglie di assegnazione: 600 minuti per i giocatori di movimento e 900 per i portieri. Per la Superettan, i centroidi sono stimati sulle altre competizioni e la distanza usa solo le dimensioni disponibili, normalizzata per la radice della quota osservata. La confidenza viene ponderata per questa quota. I passaggi corti includono i medi per i giocatori di movimento e i passaggi in trequarti approssimano quelli in avanti verso il terzo offensivo. Per i portieri la classificazione è indicativa, basata su tiri in porta affrontati, xG concessi, passaggi, lanci lunghi e relativa quota.

La squadra è quella del periodo selezionato. Gol fatti e subiti, possesso e PPDA provengono dai CSV. I totali individuali sono sommati per club, i volumi per 90 sono moltiplicati per minuti/90 prima della somma e le percentuali sono ponderate per tentativi. I valori squadra per gara usano le partite della classifica. Le statistiche aggregate sono stime perché alcuni volumi mancano e l'export non ripartisce le prestazioni dei trasferiti tra club. Le metriche prive di un equivalente rimangono vuote.

### Francia e Polonia · stagioni storiche

Eseguire `python3 scripts/import_france_poland.py ~/Downloads` con i cinque ZIP elencati in `ARCHIVES`. La stagione deriva dal nome dell’archivio. Lo script sostituisce le sole edizioni interessate, verifica gli abbinamenti con le squadre e rigenera i cluster globali con riallineamento delle etichette. I conteggi sono in `data/processed/france_poland_import_manifest.json`.

Gli export francesi 2023-2024 sono parziali. In Ligue 1 nessun giocatore supera 391 minuti. In Ligue 2 il massimo è 15 presenze individuali. Gli xA non sono disponibili nei cinque archivi. I totali di xG, gol individuali e tiri sono stimati dai valori per 90 minuti e dal minutaggio effettivo.
