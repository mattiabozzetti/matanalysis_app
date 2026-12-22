# Briefing match analyst — shortlist ABBA 2026–27

**Versione:** screening statistico preliminare  
**Scopo:** indicare video e aspetti di gioco da verificare. I percentili confrontano ciascun giocatore soltanto con il suo ruolo, campionato e stagione nel dataset locale. Non confrontano direttamente il livello dei campionati.

## Metodo e lettura

- Centrali: campione di riferimento `CB/LCB/RCB` dello stesso campionato e stagione, con almeno 700 minuti.
- Esterni: `W/AM` laterali (LW/RW/LM/RM/LAM/RAM), stesso campionato e stagione, almeno 300 minuti.
- Metriche di volume sono per 90' nei dati sorgente; quelle con `%` sono percentuali di successo.
- `P90` significa che il dato è superiore a circa il 90% del gruppo. Per errori e palloni persi, il percentile è invertito: un valore alto indica meno errori/perdite.
- N indica il numero di giocatori con dato disponibile per quella metrica; per alcuni errori il dato manca a molti giocatori.
- Percentili alti isolati non sono un giudizio complessivo. Il match analyst deve controllare contesto, ruolo effettivo, qualità degli avversari e video.

## Centrali

| Giocatore | Campione | Minuti | Metriche (percentile entro campionato) | Traccia video |
|---|---|---:|---|---|
| **Mohamed Amine Tougai** | Premier League, 2026–27; LCB; n=89 (379 minuti, sotto il filtro centrale) | 379 | Progressivi P99; precisione progressivi P99; precisione lunghi P100; duelli difensivi vinti P87; aerei vinti P90; intercetti P52; tackle P85; perdite in propria metà P96 | Segnale molto forte su palla e duelli, ma campione sotto soglia e discordante con la scheda Transfermarkt che lo associa all’Espérance. Verificare identità/registrazione della riga prima di usare i percentili. |
| **Yota Sato** | J1 League, 2026; CB; n=61 | 753 | Progressivi P95; precisione progressivi P95; precisione lunghi P89; duelli difensivi vinti P75; aerei vinti P84; intercetti P85; tackle P31; perdite P52 | Costruzione e letture/intercetti buoni nel gruppo; rivedere difesa in avanti, tackle e gestione delle perdite. |
| **Hamza Jelassi** | Tunisia Ligue 1, 2026–27; RCB; n=25 | 723 | Progressivi P96; precisione progressivi P100; precisione lunghi P96; duelli difensivi vinti P96; aerei vinti P88; intercetti P76; tackle P68; errori P70 (n=20); perdite P56 | Profilo molto completo nei dati, ma gruppo piccolo e minuti appena sopra soglia. Rivedere pressione, coperture e ritmo contro attaccanti rapidi. |
| **Gabriel Bahia** | Brasile Série B, 2026; RCB; n=87 | 1.709 | Progressivi P60; precisione progressivi P43; precisione lunghi P79; duelli difensivi vinti P93; aerei vinti P100; intercetti P100; tackle P87; errori P26 (n=34); perdite P95 | Forte su duelli, aerei e recupero; meno convincente la precisione progressiva e il percentile errori. Verificare come costruisce sotto pressione. |
| **Moussa Sissako** | Serbia Super Liga, 2026–27; RCB; n=33 | 1.647 | Progressivi P48; precisione progressivi P70; precisione lunghi P85; duelli difensivi vinti P88; aerei vinti P55; intercetti P24; tackle P12; errori P83 (n=29); perdite P61 | Buon segnale sui duelli e lanci; dato basso su intercetti/tackle. Guardare aggressività, posizionamento e difesa dell’area. |
| **Oumar Sako** | Russia Premier League, 2026–27; RCB; n=89 | 1.460 | Progressivi P51; precisione progressivi P21; precisione lunghi P84; duelli difensivi vinti P80; aerei vinti P88; intercetti P94; tackle P46; errori P21 (n=43); perdite P48 | Profilo più difensivo/aereo che progressivo; rivedere errori e qualità dell’uscita palla. |
| **Toon Raemaekers** | NB I, 2026–27; RCB; n=31 | 1.430 | Progressivi P100; precisione progressivi P90; precisione lunghi P94; duelli difensivi vinti P81; aerei vinti P84; intercetti P6; tackle P32; errori P97; perdite P97 | Costruzione e sicurezza ottime rispetto alla lega, ma attività d’intercetto/tackle bassa. Rivedere se dipende dal sistema e dalla squadra dominante. |

## Esterni alti giovani

| Giocatore | Campione | Minuti | Metriche (percentile entro campionato) | Traccia video |
|---|---|---:|---|---|
| **Rodrigo Villalba** | Paraguay Division Profesional, 2026; RM; n=77 | 1.212 | Dribbling P95; riuscita P95; dribbling terzo offensivo P97; riuscita in terzo offensivo P88; cross P83; sfide difensive P94; riuscita difensiva P52 | Profilo numericamente forte per conduzione e ampiezza. Piede destro secondo Transfermarkt. Guardare ricezioni isolate, scelta tra cross e conduzione, contributo difensivo effettivo. |
| **Tarik Essakkati** | Olanda Keuken Kampioen Divisie, 2026–27; LM; n=60–61 | 1.051 | Dribbling P98; riuscita P89; dribbling terzo offensivo P93; riuscita P92; cross P43; sfide difensive P85; riuscita difensiva P57 | Forte nel portare palla, meno volume di cross. Destro, principalmente ala sinistra ma utilizzabile anche a destra secondo Transfermarkt: verificare ampiezza e profilo funzionale sul lato destro. |
| **Daniel Kvartskhava** | Georgia Umaglesi Liga, 2026; RAM; n=38 | 311 | Dribbling P97; riuscita P53; dribbling terzo offensivo P97; riuscita P39; cross P100; sfide difensive P42; riuscita difensiva P76 | Campione molto piccolo. Volume alto di dribbling/cross ma efficacia offensiva discontinua; vedere clip complete per separare tentativi utili da forzature. Mancino da RW. |
| **Jandry Gómez** | Ecuador Liga Pro, 2026; RAM; n=69–70 | 713 | Dribbling P44; riuscita P49; dribbling terzo offensivo P63; riuscita P79; cross P17; sfide difensive P84; riuscita difensiva P100 | Segnale difensivo molto buono, ma volume di dribbling/cross basso. Mancino da RM/RW; verificare se attacca davvero la profondità e l’uno contro uno richiesti. |

## Check contratti / identità per la lista di lavoro

- **Tougai:** Transfermarkt indica Esperance, destro, scadenza 30 giugno 2027; il dataset 2026–27 lo colloca invece all’Al Ahli Tripoli con 379 minuti. Non associare i suoi percentili alla situazione contrattuale finché non viene chiarita la riga/identità della stagione.
- **Jelassi:** destro, Esperance, scadenza 30 giugno 2027; Transfermarkt riporta valore indicativo €350k.
- **Yota Sato:** destro, Nagoya, scadenza 30 giugno 2027; valore indicativo €500k.
- **Melekhin:** destro, Rostov, scadenza 30 giugno 2027; valore indicativo €3m. Non compare tra i profili con minuti del dataset selezionato, quindi non inserire percentili qui.
- **Gabriel Bahia:** destro; scheda Transfermarkt indica prestito a Novorizontino fino a dicembre 2026 e contratto col Volta Redonda fino a marzo 2027; chiarire titolarità e disponibilità.
- **Villalba:** destro, Libertad, contratto indicato fino al 31 dicembre 2026; valore indicativo €1,8m.
- **Essakkati:** destro, Helmond Sport, contratto indicato fino al 30 giugno 2027; valore indicativo €300k.
- **Kvartskhava:** mancino, RW, prestito da Iberia 1999; Transfermarkt indica termine al 31 dicembre 2026 e valore indicativo €100k.
- **Gómez:** mancino, RM/RW, Barcelona SC, contratto indicato fino al 31 dicembre 2027; valore indicativo €450k.

I valori di mercato Transfermarkt sono riferimenti pubblici, non offerte o richieste dei club. Verificare nuovamente tutti i contratti prima di contatti o decisioni.
