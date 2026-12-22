from __future__ import annotations

import html
from pathlib import Path
from typing import Any

import streamlit as st

from src.ui import inject_css
from src.metric_catalog import CARD_GROUPS
from src.gk_metric_catalog import GK_CARD_GROUPS

st.set_page_config(page_title="Football Scouting Lab", page_icon="⚽", layout="wide")


def log_home_memory(stage: str) -> None:
    try:
        status = Path("/proc/self/status").read_text().splitlines()
    except OSError:
        return
    memory = " ".join(line.strip() for line in status if line.startswith(("VmRSS:", "VmHWM:")))
    print(f"[home-v2] {stage} {memory}", flush=True)


log_home_memory("start")
inject_css()

st.markdown(
    """
<div class="home-hero">
  <div class="home-kicker">Football Scouting Lab</div>
  <div class="home-title">Glossario metriche</div>
  <div class="home-subtitle">
    La prima pagina operativa è la card dei giocatori di movimento: valori raw o possession-adjusted,
    percentili per ruolo/campionato, overall role-based e doppio radar Playing Style / Performance.
    Qui trovi il glossario operativo delle metriche usate nell’app, incluse le metriche dei portieri.
  </div>
</div>
    """,
    unsafe_allow_html=True,
)

GENERAL_DEFINITIONS = [
    ("Raw", "Valore osservato nel dataset, senza correzioni per il contesto di possesso squadra."),
    ("Possession-adjusted", "Valore corretto con formula sigmoide in base al possesso squadra. Le metriche on-ball sono leggermente penalizzate in squadre ad alto possesso e premiate in squadre a basso possesso; le off-ball fanno il contrario."),
    ("Percentile", "Posizionamento 0–100 rispetto al gruppo di riferimento selezionato. 90 significa sopra circa il 90% dei pari ruolo/contesto."),
    ("Overall role-based", "Media pesata dei punteggi di famiglia. I pesi cambiano per ruolo: ad esempio un attaccante pesa di più final product e shooting, un difensore difesa, duelli e sicurezza."),
    ("Playing Style radar", "Radar su metriche di volume: descrive quanto spesso un giocatore compie certe azioni."),
    ("Performance radar", "Radar su metriche di qualità/successo: descrive quanto bene il giocatore esegue quelle azioni."),
    ("Fit Index", "Nella pagina Similarity misura quanto il profilo percentile del giocatore è compatibile con il profilo medio del campionato target."),
    ("League Weighting", "Aumenta il peso delle feature che caratterizzano maggiormente il campionato target rispetto al riferimento generale."),
]

DEFINITIONS: dict[str, str] = {
    # Outfield
    "Goals": "Gol segnati.",
    "Assists": "Assist realizzati: ultimo passaggio che porta direttamente a un gol.",
    "Goals + Assists": "Somma di gol e assist; misura sintetica di produzione diretta.",
    "xG": "Expected Goals: probabilità cumulata che i tiri del giocatore diventino gol in base alla qualità delle occasioni.",
    "xA": "Expected Assists: probabilità cumulata che i passaggi del giocatore generino assist attesi.",
    "xG + xA": "Somma di expected goals ed expected assists; misura di minaccia offensiva attesa.",
    "Scoring attack involvement": "Coinvolgimento in azioni d’attacco che terminano con gol o situazione di scoring rilevante.",
    "Actions in box": "Azioni effettuate nell’area di rigore avversaria.",
    "Shots": "Tiri tentati.",
    "Shots on target": "Tiri nello specchio della porta.",
    "Shots on target %": "Quota di tiri che finiscono nello specchio; misura di precisione.",
    "xG per shot": "Qualità media dei tiri: xG medio per conclusione.",
    "xG conversion": "Efficienza realizzativa rispetto agli xG.",
    "Shots in box": "Tiri dall’interno dell’area di rigore.",
    "Shots outside box": "Tiri da fuori area.",
    "Key passes": "Passaggi che portano direttamente a una conclusione.",
    "Key pass accuracy": "Percentuale di key passes riusciti.",
    "Passes for a shot": "Passaggi che creano o preparano un tiro.",
    "Chances created": "Occasioni create per i compagni.",
    "Crosses": "Cross effettuati.",
    "Cross accuracy": "Percentuale di cross riusciti.",
    "Open passes received": "Passaggi ricevuti in gioco aperto.",
    "Long open passes received": "Passaggi lunghi ricevuti in gioco aperto.",
    "Super long received": "Passaggi molto lunghi ricevuti.",
    "Received in final third": "Passaggi ricevuti nell’ultimo terzo.",
    "Received in box": "Passaggi ricevuti nell’area avversaria.",
    "Dribbles": "Dribbling tentati.",
    "Successful dribbles": "Dribbling riusciti.",
    "Dribble success %": "Percentuale di dribbling riusciti.",
    "Final third dribbles": "Dribbling tentati nell’ultimo terzo.",
    "Final third dribble success %": "Percentuale di dribbling riusciti nell’ultimo terzo.",
    "Progressive passes": "Passaggi che fanno avanzare significativamente il pallone verso la porta avversaria.",
    "Progressive pass accuracy": "Percentuale di passaggi progressivi riusciti.",
    "Progressive open passes": "Passaggi progressivi in gioco aperto.",
    "Passes to final third": "Passaggi in avanti verso l’ultimo terzo.",
    "Final third pass accuracy": "Percentuale di passaggi verso l’ultimo terzo riusciti.",
    "Passes into box": "Passaggi nell’area di rigore avversaria.",
    "Final third entries": "Ingressi complessivi nell’ultimo terzo tramite passaggio o conduzione.",
    "Entries via pass": "Ingressi nell’ultimo terzo tramite passaggio.",
    "Entries via carry": "Ingressi nell’ultimo terzo portando palla.",
    "Carry": "Conduzioni palla progressive o rilevanti.",
    "Passes": "Passaggi tentati.",
    "Pass accuracy": "Percentuale di passaggi riusciti.",
    "Short pass accuracy": "Percentuale di passaggi corti riusciti.",
    "Long passes": "Passaggi lunghi tentati.",
    "Long pass accuracy": "Percentuale di passaggi lunghi riusciti.",
    "Super long pass accuracy": "Percentuale di passaggi molto lunghi riusciti.",
    "Defensive challenges": "Contrasti/duelli difensivi affrontati.",
    "Defensive challenge win %": "Percentuale di duelli difensivi vinti.",
    "Tackles": "Tackle effettuati.",
    "Tackle success %": "Percentuale di tackle riusciti.",
    "Interceptions": "Intercetti effettuati.",
    "Ball recoveries": "Palloni recuperati.",
    "Recoveries opp. half": "Recuperi palla nella metà campo avversaria.",
    "Loose ball recoveries": "Recuperi di palloni vaganti.",
    "Challenges": "Duelli complessivi affrontati.",
    "Challenge win %": "Percentuale di duelli complessivi vinti.",
    "Attacking challenges": "Duelli offensivi affrontati.",
    "Attacking challenge win %": "Percentuale di duelli offensivi vinti.",
    "Aerial challenges": "Duelli aerei affrontati.",
    "Aerial win %": "Percentuale di duelli aerei vinti.",
    "Lost balls": "Palloni persi. Metrica negativa: percentile alto significa perderne pochi rispetto al riferimento.",
    "Lost balls own half": "Palloni persi nella propria metà campo. Metrica negativa.",
    "Lost after passes": "Palloni persi dopo un passaggio. Metrica negativa.",
    "Individual losses": "Perdite individuali del pallone. Metrica negativa.",
    "Bad control": "Errori di controllo palla. Metrica negativa.",
    "Mistakes to chances": "Errori che portano a occasioni avversarie. Metrica negativa.",
    "Mistakes to goals": "Errori che portano a gol avversari. Metrica negativa.",
    # GK
    "Goals prevented": "Differenza tra xG dei tiri affrontati e gol concessi: quanti gol il portiere evita rispetto all’atteso.",
    "Goals prevented %": "Goals prevented normalizzato sul volume/qualità dei tiri affrontati.",
    "Shots saved %": "Percentuale di tiri nello specchio parati.",
    "xG per goal conceded": "xG medio necessario agli avversari per segnare un gol al portiere; più alto è meglio.",
    "Opponent xG conversion": "Conversione degli xG avversari in gol. Metrica negativa: più bassa è meglio.",
    "Close-range save %": "Percentuale di parate su tiri ravvicinati.",
    "Mid-range save %": "Percentuale di parate su tiri da media distanza.",
    "Long-range save %": "Percentuale di parate su tiri dalla lunga distanza.",
    "Shots on target faced": "Tiri nello specchio affrontati. Volume di lavoro.",
    "Opponent xG": "xG dei tiri affrontati dal portiere.",
    "Opponent shots xG": "xG cumulato dei tiri avversari affrontati.",
    "Caught shots %": "Percentuale di tiri bloccati/trattenuti senza respinta.",
    "Parried to safety %": "Percentuale di respinte verso zone sicure.",
    "Parried into danger %": "Percentuale di respinte verso zone pericolose. Metrica negativa.",
    "Caught shots": "Numero/volume di tiri bloccati.",
    "Parried to safety": "Numero/volume di respinte sicure.",
    "Parried into danger": "Numero/volume di respinte in zona pericolosa. Metrica negativa.",
    "Cross claim rate": "Quota di cross avversari controllati/attaccati efficacemente dal portiere.",
    "Interception success %": "Percentuale di uscite/intercetti riusciti su cross o passaggi.",
    "Interception attempts": "Tentativi di intercetto su cross o passaggi.",
    "Successful interceptions": "Intercetti riusciti su cross o passaggi.",
    "Opponent crosses": "Cross avversari affrontati. Volume di contesto.",
    "Sweeping actions": "Azioni da portiere-libero fuori dalla linea di porta.",
    "Successful sweeping": "Azioni di sweeping riuscite.",
    "Sweeping success %": "Percentuale di sweeping riusciti.",
    "Sweeping unsuccessful": "Sweeping non riusciti. Metrica negativa.",
    "Open play passes": "Passaggi effettuati in gioco aperto dal portiere.",
    "Open play pass accuracy %": "Percentuale di passaggi in gioco aperto riusciti.",
    "Goal-kick accuracy %": "Percentuale di rinvii dal fondo riusciti.",
    "Throws accuracy %": "Percentuale di rimesse con le mani riuscite.",
    "Long distribution share": "Quota di distribuzioni lunghe sul totale.",
    "Actions successful %": "Percentuale complessiva di azioni riuscite.",
    "Yellow cards": "Cartellini gialli. Metrica negativa.",
    "Red cards": "Cartellini rossi. Metrica negativa.",
}


def metric_definition(metric: dict[str, Any]) -> str:
    label = metric.get("label") or metric.get("column") or metric.get("derived") or "Metric"
    if label in DEFINITIONS:
        return DEFINITIONS[label]

    column = metric.get("column") or metric.get("derived") or label
    kind = metric.get("kind", "")
    if kind == "negative" or metric.get("higher_is_better") is False:
        return f"{column}. Metrica negativa: valori più bassi sono migliori; il percentile viene invertito."
    if kind == "quality":
        return f"{column}. Indicatore di qualità/efficienza: percentuali o conversioni."
    if kind == "volume":
        return f"{column}. Indicatore di volume/frequenza dell’azione."
    return f"{column}. Indicatore derivato o specifico del dataset."


def kind_label(metric: dict[str, Any]) -> str:
    kind = metric.get("kind", "metric")
    if metric.get("higher_is_better") is False or kind == "negative":
        return "negative"
    if kind in {"quality", "volume", "derived", "style"}:
        return kind
    return kind


def adjustment_label(metric: dict[str, Any]) -> str:
    adj = metric.get("adjustment", "none")
    if adj == "on_ball":
        return "on-ball"
    if adj == "off_ball":
        return "off-ball"
    return "no adj"


def render_family(group_name: str, group: dict[str, Any]) -> None:
    color = group.get("color", "#2185B2")
    metrics = group.get("metrics", [])

    parts = []
    parts.append(f'<div class="glossary-family" style="border-color:{color}38;">')
    parts.append('<div class="glossary-family-head">')
    parts.append(f'<div class="glossary-family-title" style="color:{color};">{html.escape(group_name)}</div>')
    parts.append(f'<div class="glossary-family-count">{len(metrics)} metrics</div>')
    parts.append('</div>')

    for metric in metrics:
        label = metric.get("label") or metric.get("column") or metric.get("derived") or "Metric"
        kind = kind_label(metric)
        pill_class = "glossary-pill glossary-pill-negative" if kind == "negative" else "glossary-pill"
        parts.append('<div class="glossary-row">')
        parts.append(f'<div class="glossary-label">{html.escape(label)}</div>')
        parts.append(f'<div class="glossary-def">{html.escape(metric_definition(metric))}</div>')
        parts.append(f'<div><span class="{pill_class}">{html.escape(kind)}</span></div>')
        parts.append(f'<div><span class="glossary-pill">{html.escape(adjustment_label(metric))}</span></div>')
        parts.append('</div>')

    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)


st.markdown('<div class="glossary-section-title">Concetti generali dell’app</div>', unsafe_allow_html=True)

notes = ['<div class="glossary-note-grid">']
for title, text in GENERAL_DEFINITIONS:
    notes.append('<div class="glossary-note">')
    notes.append(f'<div class="glossary-note-title">{html.escape(title)}</div>')
    notes.append(f'<div class="glossary-note-text">{html.escape(text)}</div>')
    notes.append('</div>')
notes.append('</div>')
st.markdown("".join(notes), unsafe_allow_html=True)

tab_outfield, tab_gk = st.tabs(["Giocatori di movimento", "Portieri"])

with tab_outfield:
    st.markdown('<div class="glossary-section-title">Metriche giocatori di movimento</div>', unsafe_allow_html=True)
    cols = st.columns(2)
    for i, (group_name, group) in enumerate(CARD_GROUPS.items()):
        with cols[i % 2]:
            render_family(group_name, group)

with tab_gk:
    st.markdown('<div class="glossary-section-title">Metriche portieri</div>', unsafe_allow_html=True)
    cols = st.columns(2)
    for i, (group_name, group) in enumerate(GK_CARD_GROUPS.items()):
        with cols[i % 2]:
            render_family(group_name, group)

st.markdown(
    '<div class="glossary-note" style="margin-top:1.4rem;">'
    '<div class="glossary-note-title">Nota interpretativa</div>'
    '<div class="glossary-note-text">'
    'Le metriche sono pensate come supporto allo scouting, non come giudizio assoluto. I percentili cambiano in base a stagione, '
    'ruolo selezionato, campionati di riferimento e soglia minuti. Le metriche negative sono invertite nel percentile: '
    'un punteggio alto significa comportamento migliore, cioè meno eventi negativi.'
    '</div></div>',
    unsafe_allow_html=True,
)

log_home_memory("ready")
