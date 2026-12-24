from __future__ import annotations

import html
from typing import Any

import numpy as np
import pandas as pd
import streamlit as st

from src.role_utils import COMPARISON_ROLE_LABELS
from src.competition_utils import is_big_five_mask
from src.data_loader import player_index, available_leagues, available_seasons, load_players_enriched
from src.export_utils import render_export_png_button
from src.gk_data_loader import available_gk_leagues, available_gk_seasons, load_gk_enriched
from src.gk_metric_catalog import GK_CARD_GROUPS
from src.gk_scoring import (
    format_metric_value as format_gk_metric_value,
    metric_series as gk_metric_series,
)
from src.metric_catalog import CARD_GROUPS, ROLE_BUCKETS
from src.scoring import (
    format_metric_value,
    metric_series,
)
from src.ranking_distribution import distribution_figure, profile_scores
from src.ui import inject_css

st.set_page_config(page_title="Ranking", layout="wide")
inject_css()


OUTFIELD_OVERVIEW_METRICS: list[dict[str, Any]] = [
    {"label": "Goals", "column": "Goals", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "xG + xA", "derived": "xG + xA", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Goals + Assists", "derived": "Goals + Assists", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Key passes", "column": "Key passes", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Progressive passes", "column": "Progressive passes", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Dribbles successful", "column": "Dribbles successful", "adjustment": "on_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Defensive challenges", "column": "Defensive challenges", "adjustment": "off_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Pass accuracy %", "column": "Passes accurate, %", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
]

GK_OVERVIEW_METRICS: list[dict[str, Any]] = [
    {"label": "Goals prevented", "column": "Goals prevented", "adjustment": "none", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Goals prevented %", "column": "Goals prevented, %", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
    {"label": "Shots saved %", "column": "Shots saved, %", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
    {"label": "xG per goal conceded", "column": "xG per goal conceded", "adjustment": "none", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Cross claim rate", "column": "Cross claim rate", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
    {"label": "Sweeping actions", "column": "Sweeping actions", "adjustment": "off_ball", "higher_is_better": True, "fmt": "0.00"},
    {"label": "Pass accuracy %", "column": "Passes accurate, %", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
    {"label": "Long pass accuracy %", "column": "Long passes accurate, %", "adjustment": "none", "higher_is_better": True, "fmt": "%"},
]


def metric_catalog(keeper):
    groups = GK_CARD_GROUPS if keeper else CARD_GROUPS
    overview = GK_OVERVIEW_METRICS if keeper else OUTFIELD_OVERVIEW_METRICS
    families = {"Panoramica": overview, **{k: v["metrics"] for k, v in groups.items()}}
    metrics, members, keys = {}, {}, {}
    for family, specs in families.items():
        members[family] = []
        for spec in specs:
            key = spec.get("derived") or spec["column"]
            if key not in keys:
                name = spec.get("label", key)
                if name in metrics:
                    name = f"{name} ({key})"
                keys[key] = name
                metrics[name] = spec
            members[family].append(keys[key])
    return metrics, members


def ranking_table(frame, active, selected):
    rows = []
    for idx, row in frame.iterrows():
        css = ' class="rank-current"' if idx == selected else ""
        player = html.escape(str(row["Player"]))
        club = html.escape(str(row["Team"]))
        rows.append(f'<tr{css}><td>{int(row["Pos."])}</td><td>{player}</td><td>{club}</td>'
                    f'<td>{row["Valore"]}</td></tr>')
    st.markdown(f'<div class="rank-scroll"><table class="rank-list"><thead><tr><th>#</th>'
                f'<th colspan="2">{html.escape(active)}</th><th>Valore</th></tr></thead>'
                f'<tbody>{"".join(rows)}</tbody></table></div>', unsafe_allow_html=True)


with st.sidebar:
    st.markdown("### Campione")
    is_gk = st.selectbox("Giocatori", ["Movimento", "Portieri"]) == "Portieri"
    source = load_gk_enriched() if is_gk else player_index()
    seasons = available_gk_seasons(source) if is_gk else available_seasons(source)
    season = st.selectbox("Stagione", seasons)
    data = source.loc[source.Season.astype(str).eq(str(season))] if is_gk else load_players_enriched(str(season))
    scope = st.selectbox("Campionati", ["Big Five", "Tutti", "Singolo campionato"])
    league = None
    if scope == "Singolo campionato":
        leagues = available_gk_leagues(data) if is_gk else available_leagues(data)
        league = st.selectbox("Campionato", leagues)
    role = "GK" if is_gk else st.selectbox("Ruolo", ["All positions", *ROLE_BUCKETS],
                                          format_func=lambda r: "Tutti i ruoli" if r == "All positions" else COMPARISON_ROLE_LABELS[r])
    minutes = st.number_input("Minuti minimi", 0, 6000, 900, step=100)
    mode = st.selectbox("Valori delle metriche", ["Possession-adjusted", "Raw"],
                        format_func=lambda m: "Grezzi" if m == "Raw" else "Corretti per possesso")

mask = pd.to_numeric(data["Minutes played"], errors="coerce").ge(minutes)
if scope == "Big Five":
    mask &= is_big_five_mask(data)
elif league:
    mask &= data.League.eq(league)
if not is_gk and role != "All positions":
    mask &= data["Role bucket"].eq(role)
pool = data.loc[mask]
title, export = st.columns([5, 1.3])
with title:
    st.markdown("## Ranking")
    st.caption(f"{season} · {league or scope} · {'Tutti i ruoli' if role == 'All positions' else role} · "
               f"{len(pool):,} giocatori · almeno {minutes} minuti")
with export:
    render_export_png_button("ranking")
if pool.empty:
    st.info("Nessun giocatore disponibile. Riduci i minuti minimi o cambia campionato.")
    st.stop()
if len(pool) < 20:
    st.caption("Campione ridotto. Le posizioni e i percentili possono variare sensibilmente.")

metrics, families = metric_catalog(is_gk)
series_fn = gk_metric_series if is_gk else metric_series
formatter = format_gk_metric_value if is_gk else format_metric_value
labels = pool.Player.astype(str) + " · " + pool.Team.astype(str)
if labels.duplicated().any():
    labels += " · " + pool.League.astype(str) + " · " + pool["Minutes played"].astype(str) + " min"
player_col, view_col = st.columns([1, 1.4])
selected = player_col.selectbox("Giocatore in evidenza", labels.sort_values().index.tolist(),
                                format_func=labels.get)
view = view_col.radio("Confronta", ["Metriche singole", "Famiglie", "Scelta libera"], horizontal=True)
by_group = view == "Famiglie"
values = pd.DataFrame(index=pool.index)
if by_group:
    values = profile_scores(pool, role, mode)
    options = list(values)
    defaults = [m for m in ["Overall", "Progression", "Passing Accuracy", "Duels"] if m in options]
    defaults = list(dict.fromkeys(defaults + options))[:4]
else:
    if view == "Metriche singole":
        family = st.selectbox("Famiglia di metriche", list(families))
        requested = families[family]
    else:
        requested = list(metrics)
    options = []
    for m in requested:
        spec = metrics[m]
        key = spec.get("derived") or spec["column"]
        if key in pool and pool[key].notna().any():
            options.append(m)
    defaults = options[:4]
    if view == "Scelta libera":
        options.sort()
if not options:
    st.info("Nessun valore disponibile per questa selezione.")
    st.stop()

choose, scale_col = st.columns([2.5, 1])
chosen = choose.multiselect("Dimensioni del grafico", options, default=defaults, max_selections=5)
scales = ["Punteggio", "Z-score"] if by_group else ["Z-score", "Percentile"]
if not by_group:
    scales.append("Valori per metrica")
scale = scale_col.selectbox("Scala", scales)
if not chosen:
    st.info("Seleziona da una a cinque dimensioni.")
    st.stop()
if not by_group:
    for m in (chosen if view == "Scelta libera" else options):
        values[m] = series_fn(pool, metrics[m], mode)

# A single ordering drives the chart, the player's summary and the full ranking.
direction = pd.Series({m: 1 if by_group or metrics[m].get("higher_is_better", True) else -1 for m in values})
oriented = values.mul(direction)
ranks = oriented.rank(method="min", ascending=False)
pct = oriented.rank(method="max", pct=True) * 100
pct.loc[:, values.count() < 3] = np.nan
sd = oriented.std(ddof=0)
z = (oriented - oriented.mean()).div(sd.where(sd > 1e-12))
fmt = {m: "0.0" if by_group else metrics[m].get("fmt", "0.00") for m in values}


def display(m, value):
    if fmt[m] == "%" and pd.notna(value):
        return f"{value:.1%}"
    return formatter(value, fmt[m])


if scale == "Valori per metrica":
    st.caption("Ogni metrica ha una scala propria. La linea tratteggiata indica la media del campione.")
    count = 2 if len(chosen) == 4 else min(len(chosen), 3)
    columns = st.columns(count)
    for i, m in enumerate(chosen):
        with columns[i % len(columns)]:
            fig = distribution_figure(values[[m]], labels, selected, native_format=fmt[m],
                                      lower_first=direction[m] < 0)
            st.plotly_chart(fig, theme=None, use_container_width=True, config={"displayModeBar": False}, key=f"raw_{i}")
else:
    chart = {"Punteggio": values, "Percentile": pct, "Z-score": z}[scale][chosen].dropna(axis=1, how="all")
    if not chart.empty:
        fig = distribution_figure(chart, labels, selected, standardized=scale == "Z-score")
        st.plotly_chart(fig, theme=None, use_container_width=True, config={"displayModeBar": False})
    if len(chart.columns) < len(chosen):
        st.caption("Scala non disponibile per campione ridotto o variabilità nulla in " +
                   ", ".join(m for m in chosen if m not in chart))
    st.caption("Ogni punto rappresenta un giocatore. La linea tratteggiata indica la media. "
               "Per le metriche in cui è preferibile un valore basso, il segno dello Z-score è invertito.")

summary = []
for m in chosen:
    r = ranks.at[selected, m]
    pos = f"{int(r)}° su {values[m].count()}" if pd.notna(r) else "—"
    summary.append({"Dimensione": m + (" ↓" if direction[m] < 0 else ""), "Valore": display(m, values.at[selected,m]),
                    "Media": display(m, values[m].mean()), "Posizione": pos,
                    "Percentile": pct.at[selected,m], "Z-score": z.at[selected,m]})
st.markdown(f'<div class="rank-selection">{html.escape(labels.at[selected])}</div>', unsafe_allow_html=True)
st.dataframe(pd.DataFrame(summary).round(2), hide_index=True, use_container_width=True)
if direction[chosen].lt(0).any():
    st.caption("↓ Un valore inferiore corrisponde a una posizione migliore.")

st.markdown("### Classifiche")
layout = st.radio("Formato classifica", ["Classifica completa", "Top 5 per metrica"], horizontal=True,
                  label_visibility="collapsed")
if layout == "Classifica completa":
    active = st.selectbox("Ordina per", list(dict.fromkeys(chosen + list(values))))
    targets = [active]
else:
    targets = list(values)
    panels = st.columns(2)
for i, m in enumerate(targets):
    order = ranks[m].dropna().sort_values(kind="stable").index
    if order.empty:
        continue
    idx = order if layout == "Classifica completa" else order[:5]
    table = pool.loc[idx, ["Player", "Team", "League", "Minutes played"]].copy()
    table.insert(0, "Pos.", ranks.loc[idx, m].astype(int))
    if layout != "Classifica completa":
        table["Valore"] = values.loc[idx, m].map(lambda v: display(m, v))
        with panels[i % 2]:
            ranking_table(table, m, selected)
        continue
    table.insert(2, "Ruolo", "GK" if is_gk else pool.loc[idx, "Position"])
    if "Age" in pool:
        table.insert(3, "Età", pool.loc[idx, "Age"])
    table = table.rename(columns={"Player":"Giocatore", "Team":"Squadra", "League":"Campionato", "Minutes played":"Minuti"})
    percent = fmt[m] == "%"
    table["Valore"] = values.loc[idx, m] * (100 if percent else 1)
    table["Percentile"] = pct.loc[idx, m]
    table["Z-score"] = z.loc[idx, m]
    st.dataframe(table, hide_index=True, height=min(530, 39+35*len(table)), use_container_width=True,
                 column_config={"Valore": st.column_config.NumberColumn(format="%.1f%%" if percent else "%.2f"),
                                "Percentile": st.column_config.ProgressColumn(min_value=0, max_value=100, format="%.0f"),
                                "Z-score": st.column_config.NumberColumn(format="%.2f")})
    st.download_button("Scarica classifica CSV", table.rename(columns={"Valore":m + (" (%)" if percent and "%" not in m else "")}).to_csv(index=False).encode("utf-8-sig"),
                       file_name=f"ranking_{season}.csv", mime="text/csv")
