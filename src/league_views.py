"""League comparisons on a fixed season-wide reference."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .league_style import INDEX_DEFINITIONS, METRIC_SPECS, enrich_team_features, format_metric_value, metric_series
from .ranking_distribution import distribution_figure
from .ui import light_plotly_figure

LABELS = {
    "Control": "Controllo", "Directness": "Gioco diretto", "Progression": "Progressione",
    "Pressing / Regain": "Pressione e recuperi", "Physicality": "Duelli e contrasti",
    "Width / Crossing": "Ampiezza e cross", "Technical Security": "Sicurezza tecnica",
    "Chaos / Risk": "Rischio e perdite", "Chance Threat": "Produzione offensiva",
    "Chance Quality": "Qualità delle occasioni",
}
BLUE, INK = "#2185B2", "#495E6B"


def label(name):
    return LABELS.get(name, name)


def profile(reference, selected, other):
    indices = reference[list(LABELS)].dropna(axis=1, how="all")
    if indices.empty:
        st.info("Per calcolare gli indici servono almeno due campionati con dati confrontabili.")
        return
    delta = (indices.loc[selected] - indices.mean()).dropna()
    if other is not None:
        gap = (indices.loc[selected] - indices.loc[other]).dropna()
        if not gap.empty:
            biggest = gap.abs().idxmax()
            direction = "più alto" if gap[biggest] > 0 else "più basso"
            if gap.abs().max() >= .1:
                st.write(f"La differenza maggiore riguarda {label(biggest).lower()}. "
                         f"L’indice di {reference.at[selected, 'League']} è {direction} di "
                         f"{abs(gap[biggest]):.1f} punti rispetto a {reference.at[other, 'League']}.")
    elif not delta.empty:
        traits = [f"{label(k)} ({delta[k]:+.1f})" for k in delta.abs().nlargest(3).index]
        st.write("Scarti principali dalla media dei campionati in punti di indice. " + " · ".join(traits))
    detail = st.radio("Distribuzioni", ["Indici di stile", "Componenti di un indice", "Metriche libere"],
                      horizontal=True)
    if detail == "Indici di stile":
        fields = st.multiselect("Indici da confrontare", indices.columns.tolist(), format_func=label,
                                default=indices.columns[:5].tolist())
    elif detail == "Componenti di un indice":
        group = st.selectbox("Indice da scomporre", list(LABELS), format_func=label)
        fields = [part["metric"] for part in INDEX_DEFINITIONS[group]]
    else:
        fields = st.multiselect("Metriche da confrontare", list(METRIC_SPECS),
                                default=["Passes", "Progressive passes", "Shots", "xG/team"])
    if not fields:
        st.caption("Seleziona almeno una dimensione.")
        return
    raw = reference[fields]
    sd = raw.std(ddof=0)
    z = (raw - raw.mean()).div(sd.where(sd.gt(1e-12)))
    pct = raw.rank(pct=True) * 100
    is_index = detail == "Indici di stile"
    scale = st.radio("Scala", ["Indice" if is_index else "Percentile", "Z-score"], horizontal=True)
    values = z if scale == "Z-score" else raw if is_index else pct
    values = values.loc[:, raw.count().ge(2)].dropna(axis=1, how="all")
    names = reference.Competition
    caption = f"Azzurro · {names[selected]}"
    if other is not None:
        caption += f"  |  Grigio scuro · {names[other]}"
    st.caption(caption + "  |  Linea puntinata · media. La posizione segue il valore decrescente.")
    if values.empty:
        st.info("Dati insufficienti o senza variabilità per la scala selezionata.")
    for start in range(0, len(values.columns), 5):
        block = values.iloc[:, start:start+5].rename(columns=LABELS)
        fig = distribution_figure(block, names, selected, standardized=scale == "Z-score")
        if other is not None:
            fig.add_scatter(x=list(range(len(block.columns))), y=block.loc[other], mode="lines+markers",
                            line=dict(color=INK, width=1.5, dash="dot"), marker=dict(size=9, symbol="diamond"),
                            name=names[other], hovertemplate="%{fullData.name}<br>%{y:.2f}<extra></extra>")
        st.plotly_chart(fig, use_container_width=True, key=f"league_plot_{start}")
    table = pd.DataFrame(index=fields)
    for idx in [selected, other]:
        if idx is not None:
            table[names[idx]] = [format_metric_value(k, raw.at[idx,k]) for k in fields]
    if other is not None:
        table["Scarto in SD"] = z.loc[selected] - z.loc[other]
    table["Media"] = [format_metric_value(k, raw[k].mean()) for k in fields]
    table["Z-score"] = z.loc[selected]
    table["Posizione"] = raw.rank(ascending=False, method="min").loc[selected].where(raw.count().ge(2))
    table["Leghe"] = raw.count()
    st.dataframe(table.rename(index=LABELS).round(2), use_container_width=True)
    st.caption("Gli indici combinano i percentili di almeno metà delle componenti. Per le singole metriche un valore alto indica maggiore frequenza o entità. Lo scarto in SD è la differenza tra gli Z-score del primo e del secondo campionato.")


def similar(reference, selected, visible):
    gaps = reference.loc[visible, list(LABELS)].sub(reference.loc[selected, list(LABELS)].astype(float)).abs()
    gaps = gaps.drop(index=selected, errors="ignore")
    gaps = gaps.loc[gaps.count(axis=1).ge(8)]
    if gaps.empty:
        st.caption("Nessun altro campionato visibile con almeno otto indici in comune.")
        return
    result = reference.loc[gaps.index, ["Competition", "Teams"]].rename(columns={"Competition":"Campionato","Teams":"Squadre"})
    result["Somiglianza"] = 100 - gaps.mean(axis=1)
    result["Indici comuni"] = gaps.count(axis=1)
    result["Scarto maggiore"] = gaps.idxmax(axis=1).map(LABELS)
    st.dataframe(result.nlargest(10, "Somiglianza").round(1), hide_index=True, use_container_width=True)
    st.caption("Somiglianza di stile su 100, calcolata sottraendo lo scarto assoluto medio sugli indici comuni. Il punteggio non misura la forza del campionato.")


def teams_chart(rows, names, mode):
    metric = st.selectbox("Metrica delle squadre", list(METRIC_SPECS), index=list(METRIC_SPECS).index("Progressive passes"))
    data = enrich_team_features(rows.loc[rows.Competition.isin(names)])
    values = metric_series(data, metric, mode)
    percent = METRIC_SPECS[metric]["fmt"] == "%"
    fig = go.Figure()
    for league, color in zip(names, [BLUE, INK]):
        valid = data.loc[data.Competition.eq(league) & values.notna()]
        if valid.empty:
            st.caption(f"{league} · metrica non disponibile.")
            continue
        fig.add_box(name=league, y=values.loc[valid.index], text=valid.Team, boxpoints="all",
                    jitter=.3, pointpos=0, line_color=color, fillcolor="rgba(33,133,178,.07)",
                    marker=dict(size=7, color=color), hoveron="points+boxes")
    if fig.data:
        fig.update_layout(height=360, showlegend=False, margin=dict(t=10,b=40,l=20,r=20), yaxis_title=metric)
        if percent:
            fig.update_yaxes(tickformat=".1%")
        st.plotly_chart(light_plotly_figure(fig), use_container_width=True)
        st.caption("Ogni punto rappresenta una squadra. Il riquadro contiene il 50% centrale dei valori e la linea interna indica la mediana.")


def scatter(visible, names):
    options = [k for k in [*LABELS, *METRIC_SPECS] if visible[k].notna().any()]
    if len(options) < 2:
        return
    a,b = st.columns(2)
    x = a.selectbox("Asse X", options, format_func=label)
    y = b.selectbox("Asse Y", [k for k in options if k != x], format_func=label)
    extra = st.multiselect("Altri campionati in evidenza", sorted(set(visible.Competition) - set(names)))
    data = visible.dropna(subset=[x,y])
    if data.empty:
        st.caption("Nessun campionato con entrambe le metriche.")
        return
    fig = go.Figure()
    for i, group in enumerate([data[~data.Competition.isin(names+extra)], data[data.Competition.isin(extra)],
                              *[data[data.Competition.eq(n)] for n in names]]):
        if group.empty:
            continue
        fig.add_scatter(x=group[x], y=group[y], text=group.League, customdata=group.Competition,
                        mode="markers+text" if i else "markers", textposition="top center",
                        marker=dict(size=13 if i else 8, color=["#B9C9D3","#6D96AC",BLUE,INK][i]),
                        hovertemplate="%{customdata}<br>" + label(x) + " %{x}<br>" + label(y) + " %{y}<extra></extra>")
    line=dict(width=1, dash="dot", color="#8197A6")
    fig.add_vline(x=data[x].mean(), line=line)
    fig.add_hline(y=data[y].mean(), line=line)
    fig.update_layout(showlegend=False, height=455, margin=dict(t=24,b=40,l=20,r=20))
    for axis, key in [(fig.update_xaxes,x),(fig.update_yaxes,y)]:
        axis(title=label(key), tickformat=".1%" if METRIC_SPECS.get(key,{}).get("fmt")=="%" else ".1f")
    st.plotly_chart(light_plotly_figure(fig), use_container_width=True)
    st.caption("Le linee indicano le medie dei campionati visibili con entrambe le metriche disponibili.")
