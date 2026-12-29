from __future__ import annotations

import html
import math

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.team_context import contexts, similarity, profile_chart, comparison, destination
from src.cluster_data import cluster_players

from src.export_utils import render_export_png_button
from src.team_scouting import (
    BASE_METRICS,
    CARD_GROUPS,
    STYLE_INDEX_COMPONENTS,
    available_competitions,
    available_seasons,
    build_team_profiles,
    format_metric_value,
    load_team_scouting_base,
    scatter_variable_options,
    table_columns,
)
from src.ui import inject_css, light_plotly_figure, pct_color

st.set_page_config(page_title="Team Scouting", page_icon="🧭", layout="wide")
inject_css()

st.markdown('<div class="fm-title">Team Scouting Lab</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="fm-subtitle">Ranking squadre dentro ogni campionato · stile · performance attesa · performance effettiva</div>',
    unsafe_allow_html=True,
)

export_left, export_right = st.columns([5.5, 1.2])
with export_left:
    st.write("")
with export_right:
    try:
        render_export_png_button("team_scouting_lab")
    except Exception:
        st.write("")

df = load_team_scouting_base()

with st.sidebar:
    st.markdown("### Filtri")
    seasons = available_seasons(df)
    season = st.selectbox("Stagione", seasons, index=0)

    competitions = available_competitions(df, season)
    competition = st.selectbox("Campionato", competitions, index=0)

    mode = st.selectbox("Valori delle metriche", ["Raw", "Possession-adjusted"], index=0, format_func=lambda m: "Grezzi" if m == "Raw" else "Corretti per possesso")

selected_rows = df[df["Season"].astype(str).eq(str(season)) & df["Competition"].eq(competition)]
if season == "2023-2024":
    if competition == "Ligue 1 · France":
        st.caption("Campione parziale · 14 squadre, massimo 391 minuti per giocatore. Nessun profilo raggiunge la soglia per i cluster.")
    elif competition == "Ligue 2 · France":
        st.caption("Campione parziale · L’export copre al massimo 15 presenze per giocatore.")
if competition == "Superettan · Sweden":
    st.caption("Wyscout · Gol e possesso dalla classifica. Le altre statistiche sono aggregate per squadra del periodo. I trasferimenti possono alterare i totali e alcuni giocatori non hanno dati tecnici per 90 minuti.")
if "Passes" in selected_rows and selected_rows["Passes"].isna().any():
    st.warning("Le statistiche di volume per partita non sono disponibili per tutte le squadre: alcuni confronti sono incompleti.")

team_df = build_team_profiles(df, season=season, competition=competition, mode=mode)

if team_df.empty:
    st.warning("Nessuna squadra disponibile con questi filtri.")
    st.stop()

league_code = str(team_df["Sigla"].iloc[0])
league_name = str(team_df["League"].iloc[0])
nation = str(team_df["Nation"].iloc[0])
n_teams = len(team_df)

def safe(value, fallback="—"):
    if pd.isna(value):
        return fallback
    return str(value)

def score_text(value):
    if pd.isna(value):
        return "—"
    return f"{float(value):.0f}"


DISPLAY_LABELS = {
    "Goals": "Goals / match",
    "xG/team": "xG / match",
    "xA/team": "xA / match",
    "xG+xA/team": "xG+xA / match",
    "Goals - xG": "G - xG / match",
    "Goal overperformance %": "G - xG / match %",
    "Matches": "Matches",
    "Goals total": "GF total",
    "Goals against total": "GA total",
    "Goal difference total": "GD total",
    "xG total": "xG total",
    "xGA total": "xGA total",
    "xGD total": "xGD total",
    "xA total": "xA total",
    "Goals - xG total": "G - xG total",
    "Goal overperformance total %": "G - xG total %",
}


def display_label(name: str) -> str:
    return DISPLAY_LABELS.get(str(name), str(name))


def render_bar(pct: float) -> str:
    try:
        v = max(0, min(100, float(pct)))
    except Exception:
        v = 0
    color = pct_color(v)
    return f'<div class="team-bar-track"><div class="team-bar-fill" style="width:{v:.0f}%;background:{color};color:{color};"></div></div>'

def dark_table(table: pd.DataFrame, score_cols: set[str]) -> str:
    parts = ['<div class="team-table-wrap"><table class="team-table">']
    parts.append("<thead><tr>")
    for col in table.columns:
        parts.append(f"<th>{html.escape(display_label(str(col)))}</th>")
    parts.append("</tr></thead><tbody>")
    for _, row in table.iterrows():
        parts.append("<tr>")
        for col in table.columns:
            val = row[col]
            if pd.isna(val):
                txt = "—"
            elif isinstance(val, (int, np.integer)):
                txt = f"{int(val)}"
            elif isinstance(val, (float, np.floating)):
                if col in {"Matches", "Goals total", "Goals against total", "Goal difference total"}:
                    txt = f"{float(val):.0f}"
                else:
                    txt = f"{float(val):.1f}"
            else:
                txt = str(val)

            if col == "Team":
                cell = f'<td class="team-cell">{html.escape(txt)}</td>'
            elif col in score_cols:
                try:
                    color = pct_color(float(val))
                except Exception:
                    color = "#303030"
                cell = f'<td class="num"><span class="score-pill" style="color:{color};">{html.escape(txt)}</span></td>'
            elif isinstance(val, (int, float, np.integer, np.floating)) and not pd.isna(val):
                cell = f'<td class="num">{html.escape(txt)}</td>'
            else:
                cell = f'<td>{html.escape(txt)}</td>'
            parts.append(cell)
        parts.append("</tr>")
    parts.append("</tbody></table></div>")
    return "".join(parts)

def render_ranking_panel(metric: str, table: pd.DataFrame):
    top = table.sort_values(metric, ascending=False).head(5)
    parts = ['<div class="team-ranking-panel">']
    parts.append('<div class="team-ranking-header">')
    parts.append(f'<div class="team-ranking-title">{html.escape(display_label(metric))}</div>')
    parts.append('<div class="team-ranking-context">Top 5</div>')
    parts.append('</div>')
    for i, (_, row) in enumerate(top.iterrows(), start=1):
        value = row.get(metric)
        color = pct_color(value) if not pd.isna(value) else "#303030"
        parts.append('<div class="team-ranking-row">')
        parts.append(f'<div class="team-rank">{i}</div>')
        parts.append('<div>')
        parts.append(f'<div class="team-name">{html.escape(safe(row.get("Team")))}</div>')
        parts.append(f'<div class="team-meta">GF {format_metric_value("Goals total", row.get("Goals total"))} · GA {format_metric_value("Goals against total", row.get("Goals against total"))} · GD {format_metric_value("Goal difference total", row.get("Goal difference total"))}</div>')
        parts.append('</div>')
        parts.append(f'<div class="team-value" style="color:{color};">{score_text(value)}</div>')
        parts.append('</div>')
    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)

    with st.expander(f"EXPAND · {display_label(metric)}"):
        cols = ["Team", "Goals", "xG/team", "Goals - xG", "Matches", "Goals total", "Goals against total", "Goal difference total", "xG total", "xGA total", "xGD total", "Goals - xG total", "Expected Performance", "Effective Performance", "Performance Gap", metric]
        cols = list(dict.fromkeys([c for c in cols if c in table.columns]))
        show = table.sort_values(metric, ascending=False).head(20).loc[:, cols].copy()
        integer_cols = {"Matches", "Goals total", "Goals against total", "Goal difference total"}
        for c in list(show.columns):
            if c != "Team":
                num = pd.to_numeric(show[c], errors="coerce")
                show[c] = num.round(0) if c in integer_cols else num.round(1)
        st.markdown(dark_table(show, {metric, "Expected Performance", "Effective Performance", "Performance Gap"}), unsafe_allow_html=True)


def component_percentile(table: pd.DataFrame, metric: str, higher_is_better: bool, selected_index: int) -> float:
    if metric not in table.columns:
        return float("nan")
    values = pd.to_numeric(table[metric], errors="coerce")
    pct = values.rank(pct=True, method="average") * 100
    if not higher_is_better:
        pct = 100 - pct
    try:
        return float(pct.loc[selected_index])
    except Exception:
        return float("nan")


def metric_higher_is_better(metric: str) -> bool:
    spec = BASE_METRICS.get(metric, {})
    return bool(spec.get("higher_is_better", True))


def metric_rank_label(table: pd.DataFrame, metric: str, selected_index: int, *, higher_is_better: bool | None = None) -> str:
    if metric not in table.columns:
        return "—"
    values = pd.to_numeric(table[metric], errors="coerce")
    valid = values.dropna()
    if valid.empty or selected_index not in values.index or pd.isna(values.loc[selected_index]):
        return "—"
    if higher_is_better is None:
        higher_is_better = metric_higher_is_better(metric)
    rank = values.rank(ascending=not higher_is_better, method="min").loc[selected_index]
    return f"{int(rank)}/{int(valid.shape[0])}"


def metric_scorebox(pct: float, rank_label: str) -> str:
    color = pct_color(pct) if not pd.isna(pct) else "#303030"
    return (
        '<div class="team-metric-scorebox">'
        f'<div class="team-metric-pct" style="color:{color};">{score_text(pct)}</div>'
        f'<div class="team-metric-rank">{html.escape(rank_label)}</div>'
        '</div>'
    )


def render_style_index_panel(index_name: str, components: list[dict], selected_index: int) -> str:
    index_score = team_row.get(index_name, float("nan"))
    color = pct_color(index_score) if not pd.isna(index_score) else "#303030"

    parts = ['<div class="team-metric-panel">']
    parts.append('<div class="team-metric-header">')
    parts.append(f'<div class="team-metric-title">{html.escape(index_name)}</div>')
    parts.append(f'<div class="team-style-index-score" style="color:{color};border-color:{color}80;">{score_text(index_score)}</div>')
    parts.append('</div>')
    parts.append('<div class="team-style-index-note">Composite score built from the component metrics below.</div>')

    for component in components:
        metric = component.get("metric")
        if metric not in team_row.index:
            continue
        higher = bool(component.get("higher_is_better", True))
        val = team_row.get(metric)
        pct = component_percentile(team_df, metric, higher, selected_index)
        rank_label = metric_rank_label(team_df, metric, selected_index, higher_is_better=higher)
        parts.append('<div class="team-metric-row">')
        parts.append(f'<div class="team-metric-label">{html.escape(display_label(metric))}</div>')
        parts.append(f'<div class="team-metric-value">{html.escape(format_metric_value(metric, val))}</div>')
        parts.append(render_bar(pct))
        parts.append(metric_scorebox(pct, rank_label))
        parts.append('</div>')

    parts.append('</div>')
    return "".join(parts)


selected_team = st.selectbox("Squadra", team_df["Team"].sort_values().tolist())
team_row = team_df[team_df["Team"].eq(selected_team)].iloc[0]

st.markdown(
    f"""
<div class="team-card">
  <div class="team-card-topline">
    <span class="team-tag">{html.escape(league_code)} {html.escape(league_name)}</span>
    <span class="team-tag team-tag-alt">{html.escape(str(season))}</span>
  </div>
  <div class="team-card-name">{html.escape(safe(team_row.get("Team")))}</div>
  <div class="team-card-meta">{html.escape(competition)} · {html.escape(mode)} · percentili interni al campionato</div>
  <div class="team-info-grid">
    <div class="team-info-box"><span class="team-info-label">Atteso</span><span class="team-info-value">{score_text(team_row.get("Expected Performance"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Effettivo</span><span class="team-info-value">{score_text(team_row.get("Effective Performance"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Scarto</span><span class="team-info-value">{score_text(team_row.get("Performance Gap"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Partite</span><span class="team-info-value">{format_metric_value("Matches", team_row.get("Matches"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Gol fatti</span><span class="team-info-value">{format_metric_value("Goals total", team_row.get("Goals total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Gol subiti</span><span class="team-info-value">{format_metric_value("Goals against total", team_row.get("Goals against total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Differenza reti</span><span class="team-info-value">{format_metric_value("Goal difference total", team_row.get("Goal difference total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Gol − xG</span><span class="team-info-value">{format_metric_value("Goals - xG total", team_row.get("Goals - xG total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">xG</span><span class="team-info-value">{format_metric_value("xG total", team_row.get("xG total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">xGA</span><span class="team-info-value">{format_metric_value("xGA total", team_row.get("xGA total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">xGD</span><span class="team-info-value">{format_metric_value("xGD total", team_row.get("xGD total"))}</span></div>
    <div class="team-info-box"><span class="team-info-label">Gol a partita</span><span class="team-info-value">{format_metric_value("Goals", team_row.get("Goals"))}</span></div>
  </div>
</div>
    """,
    unsafe_allow_html=True,
)

selected_index = team_df.index[team_df["Team"].eq(selected_team)][0]


st.markdown("### Profilo tattico")
profile_chart(team_df, selected_index, "team_dimensions")
with st.expander("Squadre simili e confronto tra campionati"):
    profiles = contexts(season, mode)
    match = profiles.index[profiles.Competition.eq(competition) & profiles.Team.eq(selected_team)]
    if len(match):
        origin = match[0]
        scores = similarity(profiles, origin).drop(origin).dropna()
        closest = scores.nlargest(10)
        st.caption("Stessa stagione · distanza media sugli otto indici di stile, con almeno sei valori comuni.")
        st.dataframe(profiles.loc[closest.index, ["Team", "Competition"]].assign(
            Somiglianza=closest.round(1)), hide_index=True, use_container_width=True)
        target = destination(profiles, origin, "lab_target")
        if target is not None:
            comparison(profiles, origin, target)
    else:
        st.caption("Confronto non disponibile per questo campionato.")

# Rankings
st.markdown('<div class="team-section-title">Ranking squadre</div>', unsafe_allow_html=True)
rank_metrics = [
    "Expected Performance",
    "Effective Performance",
    "Performance Gap",
    "Directness",
    "Control",
    "Progression",
    "Pressing / Regain",
    "Physicality",
    "Chaos / Risk",
]
rank_cols = st.columns(3)
for i, metric in enumerate(rank_metrics):
    if metric in team_df.columns:
        with rank_cols[i % 3]:
            render_ranking_panel(metric, team_df)

# Team Card
st.markdown('<div class="team-section-title">Dettaglio degli indici di stile</div>', unsafe_allow_html=True)
style_cols = st.columns(2)
for i, (index_name, components) in enumerate(STYLE_INDEX_COMPONENTS.items()):
    with style_cols[i % 2]:
        st.markdown(render_style_index_panel(index_name, components, selected_index), unsafe_allow_html=True)

st.markdown('<div class="team-section-title">Rendimento e statistiche di gioco</div>', unsafe_allow_html=True)
card_cols = st.columns(2)
display_groups = {k: v for k, v in CARD_GROUPS.items() if k != "Style Profile"}
for i, (family, metrics) in enumerate(display_groups.items()):
    parts = ['<div class="team-metric-panel">']
    parts.append('<div class="team-metric-header">')
    parts.append(f'<div class="team-metric-title">{html.escape(family)}</div>')
    parts.append('</div>')
    for metric in metrics:
        if metric not in team_row.index:
            continue
        val = team_row.get(metric)
        pct = team_row.get(f"{metric} percentile", val if metric in STYLE_INDEX_COMPONENTS else np.nan)
        rank_label = metric_rank_label(team_df, metric, selected_index)
        parts.append('<div class="team-metric-row">')
        parts.append(f'<div class="team-metric-label">{html.escape(display_label(metric))}</div>')
        parts.append(f'<div class="team-metric-value">{html.escape(format_metric_value(metric, val))}</div>')
        parts.append(render_bar(pct))
        parts.append(metric_scorebox(pct, rank_label))
        parts.append('</div>')
    parts.append('</div>')
    with card_cols[i % 2]:
        st.markdown("".join(parts), unsafe_allow_html=True)

# Squad / cluster composition
st.markdown('<div class="team-section-title">Profili dei giocatori in rosa</div>', unsafe_allow_html=True)

def cluster_text(value, fallback="Unclustered"):
    if pd.isna(value):
        return fallback
    value = str(value)
    return fallback if value in {"", "nan", "None"} else value

def render_cluster_composition(selected_team: str, selected_season: str) -> None:
    outfield = cluster_players(False)
    gk = cluster_players(True)

    frames = []
    if not outfield.empty:
        tmp = outfield[
            outfield["Season"].astype(str).eq(str(selected_season))
            & outfield["Team"].astype(str).eq(str(selected_team))
            & outfield["League"].eq(team_row["League"])
            & outfield["Nation"].eq(team_row["Nation"])
        ].copy()
        if not tmp.empty:
            tmp["Unit"] = tmp.get("Role bucket", "OUT")
            frames.append(tmp)

    if not gk.empty:
        tmp = gk[
            gk["Season"].astype(str).eq(str(selected_season))
            & gk["Team"].astype(str).eq(str(selected_team))
            & gk["League"].eq(team_row["League"])
            & gk["Nation"].eq(team_row["Nation"])
        ].copy()
        if not tmp.empty:
            tmp["Role bucket"] = "GK"
            tmp["Position"] = "GK"
            tmp["Unit"] = "GK"
            frames.append(tmp)

    if not frames:
        st.info("Nessuna composizione cluster disponibile per questa squadra.")
        return

    squad = pd.concat(frames, ignore_index=True, sort=False)
    squad["Minutes_sort"] = pd.to_numeric(squad.get("Minutes played"), errors="coerce").fillna(0)
    squad = squad.sort_values(["Unit", "Minutes_sort"], ascending=[True, False])

    parts = ['<div class="cluster-composition-wrap"><div class="cluster-composition-grid">']
    for h in ["Player", "Pos", "Role", "Archetype", "Cluster", "Min"]:
        parts.append(f'<div class="cluster-composition-head"><div>{h}</div></div>')
    for _, row in squad.iterrows():
        player_name = safe(row.get("Player"))
        pos = safe(row.get("Position"))
        role = safe(row.get("Role bucket"))
        archetype = cluster_text(row.get("style_cluster_short_label"), cluster_text(row.get("style_cluster_name")))
        cluster_id = cluster_text(row.get("style_cluster_id"), "—")
        mins = format_metric_value("Matches", row.get("Minutes played"))
        parts.append('<div class="cluster-composition-row">')
        parts.append(f'<div class="cluster-composition-player">{html.escape(player_name)}</div>')
        parts.append(f'<div>{html.escape(pos)}</div>')
        parts.append(f'<div>{html.escape(role)}</div>')
        parts.append(f'<div><span class="cluster-pill">{html.escape(archetype)}</span></div>')
        parts.append(f'<div>{html.escape(cluster_id)}</div>')
        parts.append(f'<div>{html.escape(mins)}</div>')
        parts.append('</div>')
    parts.append('</div></div>')
    st.markdown("".join(parts), unsafe_allow_html=True)

render_cluster_composition(selected_team, season)

# Scatter
st.markdown('<div class="team-section-title">Confronto tra squadre</div>', unsafe_allow_html=True)
variables = [v for v in scatter_variable_options() if v in team_df.columns]
s1, s2, s3 = st.columns([1, 1, 1])
with s1:
    x_var = st.selectbox("Asse X", variables, index=variables.index("Expected Performance") if "Expected Performance" in variables else 0, format_func=display_label)
with s2:
    y_var = st.selectbox("Asse Y", variables, index=variables.index("Effective Performance") if "Effective Performance" in variables else min(1, len(variables)-1), format_func=display_label)
with s3:
    extra = st.multiselect("Altre squadre in evidenza", [t for t in team_df.Team if t != selected_team])

plot_df = team_df.dropna(subset=[x_var, y_var])
if plot_df.empty:
    st.info("Nessuna squadra con entrambe le metriche disponibili.")
else:
    fig = go.Figure()
    highlighted = plot_df.Team.isin([selected_team, *extra])
    for active, subset in ((False, plot_df[~highlighted]), (True, plot_df[highlighted])):
        fig.add_scatter(x=subset[x_var], y=subset[y_var], text=subset.Team,
                        mode="markers+text" if active else "markers", textposition="top center",
                        marker=dict(size=14 if active else 9, color="#2185B2" if active else "#B9C9D3",
                                    line=dict(width=1, color="white")),
                        hovertemplate="%{text}<br>" + display_label(x_var) + " %{x:.2f}<br>" +
                                      display_label(y_var) + " %{y:.2f}<extra></extra>")
    line = dict(color="#8197A6", width=1, dash="dot")
    fig.add_vline(x=plot_df[x_var].mean(), line=line)
    fig.add_hline(y=plot_df[y_var].mean(), line=line)
    for x, y, label in [(0,1,"X sotto · Y sopra"), (1,1,"Entrambi sopra"),
                        (0,0,"Entrambi sotto"), (1,0,"X sopra · Y sotto")]:
        fig.add_annotation(x=x, y=y, xref="paper", yref="paper", text=label, showarrow=False,
                           font=dict(size=11), bgcolor="rgba(255,255,255,.8)")
    fig.update_layout(height=490, showlegend=False, margin=dict(l=20,r=20,t=20,b=40),
                      xaxis_title=display_label(x_var), yaxis_title=display_label(y_var))
    st.caption("Le linee tratteggiate indicano le medie delle squadre con entrambe le metriche disponibili.")
    st.plotly_chart(light_plotly_figure(fig), use_container_width=True)
