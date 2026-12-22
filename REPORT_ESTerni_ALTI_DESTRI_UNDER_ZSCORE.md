# Shortlist scouting — esterni alti destri U23

**Obiettivo:** trovare un esterno destro offensivo giovane per ABHA/ABBA 2026–27: ampiezza, capacità di saltare l’uomo e disponibilità a contribuire senza palla. Ricerca estesa a campionati minori e calendari solari.

## Metodo

- Fonte quantitativa: `data/processed/players_enriched.csv.gz` del progetto.
- Ruolo base: bucket `W`; filtro lato destro su RW, RAM e RM. RAM/RM sono candidati da confermare in video come esterni larghi, perché il dataset può usarli anche per trequartisti o centrocampisti di fascia.
- Età: nati dal 2006 in poi (U21 circa al momento della ricerca); minimo 450 minuti per mantenere un filtro ampio, con priorità a chi supera 700 minuti.
- Campioni: stagione 2025–26, 2026–27 e stagioni solari 2025 e 2026. Si calcola lo z-score dentro ruolo/lega/stagione, senza confrontare direttamente i percentili grezzi tra campionati.
- Quattro indici: 35% uno contro uno (dribbling, dribbling nel terzo finale e riuscita); 25% creazione/ampiezza (cross, key pass, occasioni create, passaggi in area, xA); 20% lavoro (contrasti difensivi, tackle, intercetti, recuperi); 20% minaccia (gol, xG, azioni in area, tiri e passaggi per tiro).
- Volumi con palla corretti per possesso con la formula già implementata nell’app; le percentuali di riuscita restano non corrette. Gli indici sono segnali per selezionare video, non misure assolute di qualità tra leghe.

## Shortlist iniziale

I valori grezzi sono per 90 minuti dal dataset; gli indici sono z-score medi nel campionato/stagione/ruolo del giocatore.

| Giocatore | Squadra / campionato | Stagione, minuti | 1v1 z | Creazione z | Lavoro z | Minaccia z | Profilo e fattibilità preliminare |
|---|---|---:|---:|---:|---:|---:|---|
| **Rodrigo Villalba (2006)** | Libertad, Paraguay | 2026, 1.212 | +1,08 | **+1,27** | +0,52 | +0,81 | Profilo tecnico completo: 4,68 dribbling/90 (52% riusciti), 2,67 cross, 1,34 key pass, 4,01 passaggi in area, 5,64 contrasti difensivi. Destro, ala destra naturale, contratto indicato in scadenza 31/12/2026. Potenziale priorità mercato; da verificare rinnovo, prezzo e diritti. [Transfermarkt](https://www.transfermarkt.co/rodrigo-villalba/profil/spieler/1034801) |
| **Mevlüt Şimşek (2007)** | Antalyaspor, Turchia 1. Lig | 2026–27, 966 | **+1,31** | +0,55 | +0,42 | +0,07 | Miglior segnale 1v1: 7,36 dribbling/90 con 68% di riuscita; 3,17 dribbling nel terzo finale (74% riusciti), 4,10 tackle. TFF registra contratto professionistico fino al 30/06/2029; opportunità da sviluppo, non svincolato. È aggregato dal settore giovanile, valutare minuti e traiettoria prima del contatto. [TFF](https://www.tff.org/Default.aspx?kisiId=1941109&pageId=526) |
| **Brandon Nana (2006/07)** | ES Métlaoui, Tunisia Ligue 1 | 2026–27, 907 | +0,73 | +0,84 | −0,74 | −0,03 | Esterno destro naturale, mancino: 4,37 dribbling/90, 2,68 nel terzo finale, 3,87 passaggi in area e 5,66 azioni in area. Il lavoro difensivo è sotto media e la riuscita dei dribbling nel terzo finale è bassa (33%). Contratto riportato fino al 30/06/2028 e valore TM basso (€75k): potenziale accessibile, da valutare soprattutto sul video. [Transfermarkt](https://www.transfermarkt.com/brandon-nana/profil/spieler/1457852) |
| **Mike Themsen (2006)** | Randers, Danimarca Superliga | 2026–27, 1.451 | +0,72 | +0,46 | **+1,41** | +0,65 | Profilo molto diligente: 5,71 contrasti difensivi, 2,48 tackle, 2,98 intercetti e 3,10 recuperi per 90. Produce 1,74 occasioni create e 6,14 passaggi in area, ma solo 2,73 dribbling/90. Randers ha annunciato rinnovo fino al 2030: target probabilmente oneroso, ma buon riferimento per esterno di lavoro e rifinitura. [Randers FC](https://randersfc.dk/nyheder-superliga/2026/september/mike-themsen-forlaenger-til-2030) |
| **Saúl Herrera (2008)** | Monagas, Venezuela Liga FUTVE | 2026, 551 | +0,77 | +0,33 | **+1,55** | +0,08 | Da monitorare, campione limitato. 3,59 dribbling/90, 6,37 contrasti difensivi con 67% vinti, 2,45 tackle e 3,10 recuperi. La Liga FUTVE lo descrive come esterno rapido e bravo nei duelli, ma riconosce che deve migliorare ripiegamento/recupero. Mancino, contratto riportato fino al 31/12/2026: se i dati e l’età sono corretti può essere una pista di costo contenuto, previa verifica dei documenti. [Liga FUTVE](https://ligafutve.org/saul-herrera-otro-alumno-aventajado-de-la-academia-del-monagas-sc/) |
| **Francisco Marchant (2006)** | Colo-Colo, Cile | 2025, 674 | +0,98 | +0,59 | −0,01 | +0,20 | 5,34 dribbling/90 e 1,47 occasioni create; campione non grande e contributo difensivo basso (24% contrasti vinti nel dato). Interessante soprattutto come ala di palla, da verificare status attuale e minutaggio 2026. |
| **Denis Țăroi (2008)** | UTA Arad, Romania SuperLiga | 2026–27, 674 | +0,92 | **+1,22** | −0,31 | −0,04 | Buon segnale di cross/creazione: 2,54 cross, 1,07 key pass e 1,34 occasioni create per 90; 3,61 dribbling (56% riusciti). Minuti ancora limitati; follow-up e video prima di una valutazione mercato. |
| **Helieyker Guzmán (2006)** | Once Caldas, Colombia | 2026, 693 | +0,46 | +0,87 | +0,60 | +0,33 | Campione breve ma bilanciato: 4,01 contrasti difensivi, 2,31 tackle, 3,47 recuperi e 3,18 passaggi in area per 90. Le fonti esterne lo indicano più spesso come ala sinistra/mancino, dunque è un profilo complementare da verificare, non una corrispondenza certa sul lato destro. |
| **Adin Licina (2007)** | Cremonese, Italia Serie B | 2026–27, 784 | +0,36 | +0,08 | +0,54 | +0,23 | 5,97 dribbling/90, 3,79 nel terzo finale; segnali di 1v1, ma creazione/ultima giocata nella media o sotto. Profilo da sviluppo, accessibilità da verificare. |
| **Justin Ellis (2007)** | Orlando City, MLS | 2026, 1.663 | +0,64 | −0,04 | −1,23 | +0,36 | Dribbling efficace (3,68/90, 60% riusciti) e 3,90 azioni in area; apporto difensivo basso. Categoria dati/posizione `RM`, ma la MLS lo elenca come attaccante/centroavanti in alcuni roster: considerarlo solo se video conferma ruolo largo. |

## Priorità consigliate

1. **Villalba** — prima verifica contrattuale: destro, ala destra, profilo equilibrato e possibile scadenza a fine 2026.
2. **Şimşek** — miglior specialista 1v1; chiedere disponibilità solo dopo verifica percorso/minuti, sapendo della scadenza 2029.
3. **Nana** — pista low-cost in Tunisia, con upside di dribbling e ingressi in area; rischio: poca fase difensiva e contratto 2028.
4. **Herrera** — monitoraggio di prospettiva in Venezuela; dato piccolo ma segnali difensivi forti. Controllare età effettiva: fonti riportano date discordanti tra maggio e novembre 2008.
5. **Țăroi / Marchant / Licina** — follow-up per ampiezza e creatività, da aggiornare con campione più grande e visione video.
6. **Themsen** — profilo di sistema utile ma contratto lungo; più benchmark che obiettivo economico.

## Fuori dalla shortlist mercato

- **Zadok Yohanna**: ottimi numeri AIK, ma trasferimento al Brighton nel giugno 2026 con fee riportata record per l’Allsvenskan; non accessibile.
- **Cavan Sullivan**: volumi eccellenti ma Philadelphia/accordo futuro con Manchester City; non target realistico. Inoltre, verificare che la colonna di ruolo in dataset (“RM”) rifletta davvero la posizione in ampiezza.
- **Douglas Owusu**: forti indicatori ma trasferimento da Stella Rossa a Hapoel Tel Aviv nel 2026 per circa €2m e contratto riportato fino al 2030.
- **Mathis Lambourde**: buoni indicatori, ma Servette lo ha acquistato con contratto fino al 2030; nel dataset è RAM e può essere più punta/seconda punta.

## Limiti e prossimi controlli

- Alcuni nomi/ruoli sono aggregati come RAM o RM: controllare heatmap, starting positions e video per distinguere ala larga, trequartista e attaccante.
- Il dato difensivo di un’ala dipende molto dal pressing e dalle consegne dell’allenatore; guardare intensità, tempi di pressione e rientro, non solo il conteggio.
- Fare il controllo Transfermarkt/club per durata contrattuale, agente, valore, titolarità e clausole al momento del contatto. La disponibilità riportata qui è preliminare.
- I dati del 2025 vanno considerati più deboli quando il giocatore ha cambiato ruolo o squadra; il campione sotto 700 minuti è solo un invito al follow-up.
