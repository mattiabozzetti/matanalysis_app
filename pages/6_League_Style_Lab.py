from __future__ import annotations

import html

import numpy as np
import pandas as pd
from src import league_views as views
import streamlit as st
from src.season_filters import league_filter

from src.export_utils import render_export_png_button
from src.league_style import (
    CARD_GROUPS,
    INDEX_DEFINITIONS,
    METRIC_SPECS,
    aggregate_league_profiles,
    available_seasons,
    format_metric_value,
    league_display_columns,
    load_team_league_base,
)
from src.ui import inject_css, pct_color

st.set_page_config(page_title="League Style Lab", page_icon="🌍", layout="wide")
inject_css()

st.markdown('<div class="fm-title">League Style Lab</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="fm-subtitle">Confronta lo stile dei campionati e la distribuzione delle squadre nella stessa stagione.</div>',
    unsafe_allow_html=True,
)

export_left, export_right = st.columns([5.5, 1.2])
with export_left:
    st.write("")
with export_right:
    try:
        render_export_png_button("league_style_lab")
    except Exception:
        st.write("")

df = load_team_league_base()

with st.sidebar:
    st.markdown("### Filtri")
    seasons = available_seasons(df)
    season = st.selectbox("Stagione", seasons, key="lab_season")
    editions = [season]
    year = season[:4]
    if "-" in season and year in seasons and st.checkbox(f"Includi i campionati su anno solare {year}"):
        editions.append(year)
    mode = st.selectbox("Valori delle metriche", ["Raw", "Possession-adjusted"], format_func=lambda m: "Grezzi" if m == "Raw" else "Corretti per possesso")
    aggregation = st.selectbox("Profilo del campionato", ["Median team profile", "Mean team profile"], format_func=lambda a: "Mediana" if a.startswith("Median") else "Media")

    min_teams = st.number_input("Minimo di squadre per campionato", 2, 24, 6)
    show_only = st.checkbox("Limita i campionati visibili")

season_rows = df.loc[df["Season"].astype(str).isin(editions)].copy()
if len(editions) > 1:
    season_rows["Competition"] = season_rows.Competition + " · " + season_rows.Season.astype(str)
if "Passes" in season_rows and season_rows["Passes"].isna().any():
    st.warning("Per alcune squadre le statistiche per partita non sono disponibili: i confronti basati sui volumi sono incompleti.")

league = aggregate_league_profiles(season_rows, season=editions, mode=mode, aggregation=aggregation, min_teams=min_teams)

if league.empty:
    st.warning("Nessun campionato disponibile con questi filtri.")
    st.stop()

reference = league
if show_only:
    options = league["Competition"].sort_values().tolist()
    selected = st.sidebar.multiselect("Campionati", options, default=options[: min(10, len(options))])
    league = league[league["Competition"].isin(selected)].copy()

if league.empty:
    st.warning("Nessun campionato selezionato.")
    st.stop()


def safe(value, fallback="—"):
    if pd.isna(value):
        return fallback
    return str(value)


def score_text(value):
    if pd.isna(value):
        return "—"
    return f"{float(value):.0f}"


def value_text(metric_name: str, value: float) -> str:
    return format_metric_value(metric_name, value)


def metric_pct(row: pd.Series, metric_name: str) -> float:
    return row.get(f"{metric_name} percentile", np.nan)


def render_bar(pct: float) -> str:
    if pd.isna(pct):
        return ""
    try:
        v = max(0, min(100, float(pct)))
    except Exception:
        v = 0
    color = pct_color(v)
    return f'<div class="league-bar-track"><div class="league-bar-fill" style="width:{v:.0f}%;background:{color};color:{color};"></div></div>'


def _dark_table(df: pd.DataFrame, numeric_score_cols: set[str] | None = None) -> str:
    numeric_score_cols = numeric_score_cols or set()
    parts = ['<div class="league-table-wrap"><table class="league-table">']
    parts.append("<thead><tr>")
    for col in df.columns:
        parts.append(f"<th>{html.escape(str(col))}</th>")
    parts.append("</tr></thead><tbody>")

    for _, row in df.iterrows():
        parts.append("<tr>")
        for col in df.columns:
            val = row[col]
            if pd.isna(val):
                txt_val = "—"
            elif isinstance(val, (int, np.integer)):
                txt_val = f"{int(val)}"
            elif isinstance(val, (float, np.floating)):
                txt_val = f"{float(val):.1f}"
            else:
                txt_val = str(val)

            if col == "Competition":
                cell = f'<td class="league-cell">{html.escape(txt_val)}</td>'
            elif col == "Reliability":
                cell = f'<td><span class="reliability">{html.escape(txt_val)}</span></td>'
            elif col in numeric_score_cols:
                try:
                    color = pct_color(float(val))
                except Exception:
                    color = "#303030"
                cell = f'<td class="num"><span class="score-pill" style="color:{color};">{html.escape(txt_val)}</span></td>'
            elif isinstance(val, (int, float, np.integer, np.floating)) and not pd.isna(val):
                cell = f'<td class="num">{html.escape(txt_val)}</td>'
            else:
                cell = f'<td>{html.escape(txt_val)}</td>'
            parts.append(cell)
        parts.append("</tr>")

    parts.append("</tbody></table></div>")
    return "".join(parts)


def render_ranking_panel(index_name: str, table: pd.DataFrame):
    table = table.dropna(subset=[index_name])
    top = table.sort_values(index_name, ascending=False).head(5)
    parts = []
    parts.append('<div class="league-ranking-panel">')
    parts.append('<div class="league-ranking-header">')
    parts.append(f'<div class="league-ranking-title">{html.escape(views.label(index_name))}</div>')
    parts.append('<div class="league-ranking-context">Top 5</div>')
    parts.append('</div>')
    for i, (_, row) in enumerate(top.iterrows(), start=1):
        parts.append('<div class="league-ranking-row">')
        parts.append(f'<div class="league-rank">{i}</div>')
        parts.append('<div>')
        parts.append(f'<div class="league-name">{html.escape(row["Sigla"] + " " + row["Competition"])}</div>')
        parts.append(f'<div class="league-meta">{int(row["Teams"])} squadre · {safe(row["Reliability"])}</div>')
        parts.append('</div>')
        parts.append(f'<div class="league-value" style="color:{pct_color(row[index_name])};">{score_text(row[index_name])}</div>')
        parts.append('</div>')
    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)
    with st.expander(f"Classifica · {views.label(index_name)}"):
        show = table.sort_values(index_name, ascending=False).head(20)[["Competition", "Teams", "Reliability", index_name]].copy()
        show[index_name] = show[index_name].round(1)
        st.markdown(_dark_table(show, {index_name}), unsafe_allow_html=True)


# Hero
options = sorted(league.Competition)
with st.sidebar:
    selected_competition = league_filter("Campionato", options, key="lab_league",
        index=next((i for i, name in enumerate(options) if name.startswith("Serie A · Italy")), 0))
st.subheader(selected_competition)
other_name = st.selectbox("Confronta con", [n for n in options if n != selected_competition],
                          index=None, placeholder="Scegli un altro campionato")
names = [selected_competition] + ([other_name] if other_name else [])
indices = reference.index[reference.Competition.eq(selected_competition)]
selected = indices[0]
other = reference.index[reference.Competition.eq(other_name)][0] if other_name else None
league_row = reference.loc[selected]
st.caption(f"{len(reference)} campionati di riferimento · {len(league)} visibili · la selezione di visibilità mantiene fissi indici e percentili.")
poss = value_text("Ball possession %", league_row.get("Ball possession %"))
xg = value_text("xG/team", league_row.get("xG/team"))
shots = value_text("Shots", league_row.get("Shots"))
teams = int(league_row.get("Teams", 0))

st.markdown(
    f"""
<div class="league-card">
  <div class="league-card-topline">
    <span class="league-tag">{html.escape(league_row["Sigla"])} {html.escape(safe(league_row["Nation"]))}</span>
    <span class="league-tag league-tag-alt">{html.escape(str(league_row["Season"]))}</span>
  </div>
  <div class="league-card-name">{html.escape(safe(league_row["League"]))}</div>
  <div class="league-card-meta">{html.escape(safe(league_row["Competition"]))} · {"Grezzi" if mode == "Raw" else "Corretti per possesso"} · {"Mediana" if aggregation.startswith("Median") else "Media"}</div>
  <div class="league-info-grid">
    <div class="league-info-box"><span class="league-info-label">Squadre</span><span class="league-info-value">{teams}</span></div>
    <div class="league-info-box"><span class="league-info-label">Copertura</span><span class="league-info-value">{html.escape(safe(league_row["Reliability"]))}</span></div>
    <div class="league-info-box"><span class="league-info-label">Possesso</span><span class="league-info-value">{poss}</span></div>
    <div class="league-info-box"><span class="league-info-label">xG/squadra</span><span class="league-info-value">{xg}</span></div>
    <div class="league-info-box"><span class="league-info-label">Tiri/squadra</span><span class="league-info-value">{shots}</span></div>
  </div>
</div>
    """,
    unsafe_allow_html=True,
)

section = st.radio("Analisi", ["Profilo", "Dettaglio metriche", "Classifiche", "Mappa"], horizontal=True)
if section == "Profilo":
    views.profile(reference, selected, other)
    st.markdown("### Distribuzione delle squadre")
    views.teams_chart(season_rows, names, mode)
    st.markdown("### Campionati con stile simile")
    views.similar(reference, selected, league.index)
elif section == "Dettaglio metriche":
    st.caption("Valore aggregato e percentile del campionato principale. Per le metriche negative il percentile premia i valori più bassi.")
    card_cols = st.columns(2)
    for i, (family, metrics) in enumerate(CARD_GROUPS.items()):
        parts = []
        parts.append('<div class="league-metric-panel">')
        parts.append('<div class="league-metric-header">')
        parts.append(f'<div class="league-metric-title">{html.escape(family)}</div>')
        parts.append('</div>')
        for metric_name in metrics:
            if metric_name not in league_row.index:
                continue
            val = league_row.get(metric_name)
            pct = metric_pct(league_row, metric_name)
            color = pct_color(pct) if not pd.isna(pct) else "#303030"
            parts.append('<div class="league-metric-row">')
            parts.append(f'<div class="league-metric-label">{html.escape(metric_name)}</div>')
            parts.append(f'<div class="league-metric-value">{html.escape(value_text(metric_name, val))}</div>')
            parts.append(render_bar(pct))
            parts.append(f'<div class="league-metric-pct" style="color:{color};">{score_text(pct)}</div>')
            parts.append('</div>')
        parts.append('</div>')
        with card_cols[i % 2]:
            st.markdown("".join(parts), unsafe_allow_html=True)

    # Scatter lab
elif section == "Classifiche":
    summary_indices = list(views.LABELS)
    # Rankings
    st.markdown('<div class="league-section-title">Ranking campionati per stile</div>', unsafe_allow_html=True)
    rank_cols = st.columns(3)
    for i, idx in enumerate(summary_indices):
        if league[idx].notna().any():
            with rank_cols[i % 3]:
                render_ranking_panel(idx, league)

    # Complete table
    st.markdown('<div class="league-section-title">Tutti i campionati</div>', unsafe_allow_html=True)
    table_cols = [c for c in league_display_columns() if c in league.columns]
    table = league[table_cols].copy()
    for c in table.columns:
        if c not in ["Sigla", "Competition", "Reliability"]:
            if pd.api.types.is_numeric_dtype(table[c]):
                table[c] = table[c].round(1)
    score_cols = set([c for c in table.columns if c in INDEX_DEFINITIONS])
    st.download_button("Scarica dati CSV", league.to_csv(index=False).encode("utf-8-sig"), f"campionati_{season}.csv", "text/csv")
    st.markdown(_dark_table(table.sort_values("Competition"), score_cols), unsafe_allow_html=True)

else:
    views.scatter(league, names)
