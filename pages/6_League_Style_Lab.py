from __future__ import annotations

import html
import math

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from src.export_utils import render_export_png_button
from src.league_style import (
    CARD_GROUPS,
    INDEX_DEFINITIONS,
    METRIC_SPECS,
    aggregate_league_profiles,
    available_competitions,
    available_seasons,
    format_metric_value,
    league_display_columns,
    load_team_league_base,
    scatter_variable_options,
)
from src.ui import inject_css, light_plotly_figure, pct_color

st.set_page_config(page_title="League Style Lab", page_icon="🌍", layout="wide")
inject_css()

st.markdown('<div class="fm-title">LEAGUE STYLE LAB</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="fm-subtitle">Overview di tutti i campionati · Team Dataset + xG/xA derivati dai giocatori · indici stilistici 0–100</div>',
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
    st.markdown("### League Style filters")
    seasons = available_seasons(df)
    season = st.selectbox("Season", seasons, index=0)
    mode = st.selectbox("Metric value", ["Raw", "Possession-adjusted"], index=0)
    aggregation = st.selectbox("Aggregation", ["Median team profile", "Mean team profile"], index=0)

    st.markdown('<div class="control-label">Minimum teams per league</div>', unsafe_allow_html=True)
    if "league_min_teams" not in st.session_state:
        st.session_state["league_min_teams"] = 6
    mt1, mtv, mt2 = st.columns([0.9, 1.5, 0.9])
    with mt1:
        if st.button("−", key="league_min_teams_minus", use_container_width=True):
            st.session_state["league_min_teams"] = max(2, int(st.session_state["league_min_teams"]) - 1)
    with mt2:
        if st.button("+", key="league_min_teams_plus", use_container_width=True):
            st.session_state["league_min_teams"] = min(24, int(st.session_state["league_min_teams"]) + 1)
    min_teams = int(st.session_state["league_min_teams"])
    with mtv:
        st.markdown(f'<div class="minute-stepper-value">{min_teams}</div>', unsafe_allow_html=True)

    show_only = st.selectbox("Show leagues", ["All leagues", "Custom selection"], index=0)

season_rows = df[df["Season"].astype(str).eq(str(season))]
if "Passes" in season_rows and season_rows["Passes"].isna().any():
    st.warning("Per alcune squadre le statistiche per partita non sono disponibili: i confronti basati sui volumi sono incompleti.")

league = aggregate_league_profiles(df, season=season, mode=mode, aggregation=aggregation, min_teams=min_teams)

if league.empty:
    st.warning("Nessun campionato disponibile con questi filtri.")
    st.stop()

if show_only == "Custom selection":
    options = league["Competition"].sort_values().tolist()
    selected = st.sidebar.multiselect("Leagues", options, default=options[: min(10, len(options))])
    if selected:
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
    top = table.sort_values(index_name, ascending=False).head(5)
    parts = []
    parts.append('<div class="league-ranking-panel">')
    parts.append('<div class="league-ranking-header">')
    parts.append(f'<div class="league-ranking-title">{html.escape(index_name)}</div>')
    parts.append('<div class="league-ranking-context">Top 5</div>')
    parts.append('</div>')
    for i, (_, row) in enumerate(top.iterrows(), start=1):
        parts.append('<div class="league-ranking-row">')
        parts.append(f'<div class="league-rank">{i}</div>')
        parts.append('<div>')
        parts.append(f'<div class="league-name">{html.escape(row["Sigla"] + " " + row["Competition"])}</div>')
        parts.append(f'<div class="league-meta">{int(row["Teams"])} teams · {safe(row["Reliability"])}</div>')
        parts.append('</div>')
        parts.append(f'<div class="league-value" style="color:{pct_color(row[index_name])};">{score_text(row[index_name])}</div>')
        parts.append('</div>')
    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)
    with st.expander(f"EXPAND · {index_name}"):
        show = table.sort_values(index_name, ascending=False).head(20)[["Sigla", "League", "Nation", "Teams", "Reliability", index_name]].copy()
        show[index_name] = show[index_name].round(1)
        st.markdown(_dark_table(show, {index_name}), unsafe_allow_html=True)


# Hero
summary_indices = ["Directness", "Control", "Progression", "Chance Threat", "Pressing / Regain", "Physicality", "Chaos / Risk"]
pills = []
for idx in summary_indices[:6]:
    if idx in league.columns and league[idx].notna().any():
        r = league.sort_values(idx, ascending=False).iloc[0]
        pills.append(f'<span class="league-pill">{html.escape(idx)}: {html.escape(r["Sigla"] + " " + r["Competition"])}</span>')

st.markdown(
    f"""
<div class="league-hero">
  <div class="league-kicker">League Style Lab</div>
  <div class="league-title">All Leagues Overview</div>
  <div class="league-subtitle">
    Questa pagina confronta tutti i campionati presenti nel dataset usando indici stilistici aggregati.
    I punteggi indicano intensità dello stile, non qualità assoluta del campionato.
  </div>
  <div class="league-pill-row">
    <span class="league-pill">{html.escape(str(season))}</span>
    <span class="league-pill">{html.escape(mode)}</span>
    <span class="league-pill">{html.escape(aggregation)}</span>
    <span class="league-pill">Leagues n = {len(league)}</span>
    {''.join(pills)}
  </div>
</div>
    """,
    unsafe_allow_html=True,
)

# Rankings
st.markdown('<div class="league-section-title">Ranking campionati per stile</div>', unsafe_allow_html=True)
rank_cols = st.columns(3)
for i, idx in enumerate(summary_indices):
    if idx in league.columns:
        with rank_cols[i % 3]:
            render_ranking_panel(idx, league)

# Complete table
st.markdown('<div class="league-section-title">All Leagues Table</div>', unsafe_allow_html=True)
table_cols = [c for c in league_display_columns() if c in league.columns]
table = league[table_cols].copy()
for c in table.columns:
    if c not in ["Sigla", "Competition", "Reliability"]:
        if pd.api.types.is_numeric_dtype(table[c]):
            table[c] = table[c].round(1)
score_cols = set([c for c in table.columns if c in INDEX_DEFINITIONS])
st.markdown(_dark_table(table.sort_values("Competition"), score_cols), unsafe_allow_html=True)

# League card
st.markdown('<div class="league-section-title">League Card</div>', unsafe_allow_html=True)
selected_competition = st.selectbox("Select league card", league["Competition"].sort_values().tolist())
league_row = league[league["Competition"].eq(selected_competition)].iloc[0]

poss = value_text("Ball possession %", league_row.get("Ball possession %"))
xg = value_text("xG/team", league_row.get("xG/team"))
shots = value_text("Shots", league_row.get("Shots"))
teams = int(league_row.get("Teams", 0))

st.markdown(
    f"""
<div class="league-card">
  <div class="league-card-topline">
    <span class="league-tag">{html.escape(league_row["Sigla"])} {html.escape(safe(league_row["Nation"]))}</span>
    <span class="league-tag league-tag-alt">{html.escape(str(season))}</span>
  </div>
  <div class="league-card-name">{html.escape(safe(league_row["League"]))}</div>
  <div class="league-card-meta">{html.escape(safe(league_row["Competition"]))} · {html.escape(mode)} · {html.escape(aggregation)}</div>
  <div class="league-info-grid">
    <div class="league-info-box"><span class="league-info-label">Teams</span><span class="league-info-value">{teams}</span></div>
    <div class="league-info-box"><span class="league-info-label">Reliability</span><span class="league-info-value">{html.escape(safe(league_row["Reliability"]))}</span></div>
    <div class="league-info-box"><span class="league-info-label">Possession</span><span class="league-info-value">{poss}</span></div>
    <div class="league-info-box"><span class="league-info-label">xG/team</span><span class="league-info-value">{xg}</span></div>
    <div class="league-info-box"><span class="league-info-label">Shots/team</span><span class="league-info-value">{shots}</span></div>
  </div>
</div>
    """,
    unsafe_allow_html=True,
)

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
st.markdown('<div class="league-section-title">Scatter Lab</div>', unsafe_allow_html=True)
variables = [v for v in scatter_variable_options() if v in league.columns]
s1, s2, s3 = st.columns([1, 1, 1])
with s1:
    x_var = st.selectbox("X variable", variables, index=variables.index("Control") if "Control" in variables else 0)
with s2:
    y_var = st.selectbox("Y variable", variables, index=variables.index("Directness") if "Directness" in variables else min(1, len(variables)-1))
with s3:
    highlight = st.selectbox("Highlight league", ["None", *league["Competition"].sort_values().tolist()], index=0)

import plotly.graph_objects as go

plot_df = league.dropna(subset=[x_var, y_var]).copy()
plot_df["hover_text"] = (
    plot_df["Sigla"].astype(str)
    + " "
    + plot_df["Competition"].astype(str)
    + "<br>Teams: "
    + plot_df["Teams"].astype(int).astype(str)
    + "<br>Reliability: "
    + plot_df["Reliability"].astype(str)
    + f"<br>{x_var}: "
    + plot_df[x_var].round(2).astype(str)
    + f"<br>{y_var}: "
    + plot_df[y_var].round(2).astype(str)
)

fig = go.Figure()

base_df = plot_df.copy()
selected_df = pd.DataFrame()
if highlight != "None":
    selected_df = plot_df[plot_df["Competition"].eq(highlight)].copy()
    base_df = plot_df[~plot_df["Competition"].eq(highlight)].copy()

fig.add_trace(
    go.Scatter(
        x=base_df[x_var],
        y=base_df[y_var],
        mode="markers",
        text=base_df["hover_text"],
        hovertemplate="%{text}<extra></extra>",
        marker=dict(
            size=np.clip(base_df["Teams"].astype(float) * 2.1, 14, 42),
            color="rgba(16,22,43,0.84)",
            line=dict(color="#2185B2", width=2.2),
            opacity=0.88,
        ),
        name="Leagues",
    )
)

if not selected_df.empty:
    fig.add_trace(
        go.Scatter(
            x=selected_df[x_var],
            y=selected_df[y_var],
            mode="markers+text",
            text=selected_df["Sigla"],
            textposition="middle center",
            customdata=selected_df["hover_text"],
            hovertemplate="%{customdata}<extra></extra>",
            marker=dict(
                size=np.clip(selected_df["Teams"].astype(float) * 2.6, 36, 54),
                color="#EAF5FB",
                line=dict(color="#2185B2", width=1.5),
                opacity=1.0,
            ),
            textfont=dict(color="#070A18", size=11),
            name="Selected",
        )
    )

fig.update_layout(
    template="plotly_dark",
    height=620,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(10,16,36,0.45)",
    font=dict(color="#303030"),
    legend=dict(font=dict(color="#303030")),
    margin=dict(l=30, r=30, t=40, b=40),
    xaxis=dict(
        title=x_var,
        gridcolor="rgba(255,255,255,0.10)",
        zerolinecolor="rgba(255,255,255,0.12)",
    ),
    yaxis=dict(
        title=y_var,
        gridcolor="rgba(255,255,255,0.10)",
        zerolinecolor="rgba(255,255,255,0.12)",
    ),
)
st.plotly_chart(light_plotly_figure(fig), use_container_width=True)
