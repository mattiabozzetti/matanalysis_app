"""Finder thresholds and graphics use the same unfiltered reference population."""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .ranking_distribution import distribution_figure
from .finder_visual_component import draw, violin


def standardize(values):
    sd = values.std(ddof=0)
    if pd.isna(sd) or sd <= 1e-12:
        return values * np.nan
    return (values - values.mean()) / sd


def metric_histogram(slot, axis, included, start, end, bounds, key, unit):
    """Send only bin counts to the browser, even for large reference pools."""
    bins = min(40, max(8, int(np.sqrt(len(axis)))))
    counts, edges = np.histogram(axis, bins=bins, range=(start, end))
    hits, _ = np.histogram(axis[included], bins=edges)
    centers = (edges[:-1] + edges[1:]) / 2
    hover = [[f"{a:.4g} – {b:.4g}", int(n), int(h)]
             for a, b, n, h in zip(edges, edges[1:], counts, hits)]
    fig = go.Figure()
    for heights, color in [(hits, "#2185B2"), (counts-hits, "#D5E0E7")]:
        fig.add_bar(x=centers, y=heights, marker_color=color, customdata=hover,
                    hovertemplate="%{customdata[0]}<br>Campione · %{customdata[1]}<br>Inclusi · %{customdata[2]}<extra></extra>")
    for x in bounds:
        fig.add_vline(x=x, line_color="#2185B2", line_width=1)
    median = float(axis.median())
    fig.add_vline(x=median, line_color="#495E6B", line_dash="dot", line_width=1)
    fig.add_annotation(x=median, y=1, yref="paper", yanchor="bottom", showarrow=False,
                       xanchor="left" if median < (start+end)/2 else "right",
                       text=f"Mediana {median:.3g}", font=dict(size=11))
    fig.update_layout(height=155, margin=dict(l=12, r=12, t=25, b=24), showlegend=False,
                      barmode="stack", bargap=.12, template="plotly_white",
                      font=dict(family="Roboto, Arial, sans-serif", size=11, color="#303030"),
                      hoverlabel=dict(bgcolor="white", font_color="#303030"))
    fig.update_xaxes(range=[start, end], nticks=5, fixedrange=True, showgrid=False,
                     zeroline=False, title=None, ticksuffix="°" if unit == "Percentile" else "")
    fig.update_yaxes(visible=False, fixedrange=True, rangemode="tozero")
    slot.plotly_chart(fig, key=f"hist_{key}", theme=None, use_container_width=True,
                      config={"displayModeBar": False, "scrollZoom": False})


def threshold_input(reference, candidates, metric, default, direction, key, chart_type="Istogramma"):
    values = pd.to_numeric(reference[metric], errors="coerce").replace([np.inf, -np.inf], np.nan).dropna()
    if values.empty:
        st.caption("Nessun dato disponibile.")
        return None
    low, high = float(values.min()), float(values.max())
    if low == high:
        pad = max(abs(low)*.05, .01)
        metric_histogram(st, values, values.notna(), low-pad, high+pad, (), key, "Valore")
        st.caption(f"Valore unico nel campione · {low:g} su {len(values)} giocatori")
        return low, high

    unit = st.radio(f"Scala · {metric}", ["Valore", "Z-score", "Percentile"],
                    horizontal=True, key="scale_" + key, label_visibility="collapsed")
    mean, sd = float(values.mean()), float(values.std(ddof=0))
    if unit == "Percentile":
        axis = (values.rank(method="average") - 1) * 100 / (len(values)-1)
        start, end = 0., 100.
        cut = float(np.interp(default, np.sort(values), np.linspace(0, 100, len(values))))
    elif unit == "Z-score":
        axis = (values-mean)/sd
        start, end = float(axis.min()), float(axis.max())
        cut = (default-mean)/sd
    else:
        axis, start, end, cut = values, low, high, default
    cut = float(np.clip(cut, start, end))
    initial = (cut, end) if direction == "min" else (start, cut)
    chart = st.empty()
    step = (end-start)/500 if unit != "Percentile" else 1.
    decimals = max(1, min(6, int(np.ceil(-np.log10(step)))))
    left, right = st.slider(f"Intervallo · {metric}", start, end, initial, step=step,
                            format=f"%.{decimals}f", label_visibility="collapsed",
                            key=f"{key}_{unit}_{start}_{end}_{cut}_{direction}")
    def raw(x):
        if x <= start:
            return low
        if x >= end:
            return high
        if unit == "Percentile":
            return float(values.quantile(x/100))
        return float(np.clip(x*sd+mean, low, high)) if unit == "Z-score" else x

    lo, hi = raw(left), raw(right)
    # Use the same inclusive bounds for the bars, counts and shortlist.
    included = values.between(lo, hi)
    if chart_type == "Violino":
        labels = reference.Player.astype(str) + " · " + reference.Team.astype(str)
        draw(chart, violin(axis, labels, included, start, end, (left, right),
                           suffix="°" if unit == "Percentile" else ""), f"violin_{key}")
    else:
        metric_histogram(chart, axis, included, start, end, (left, right), key, unit)
    passing = int(included.reindex(candidates.index, fill_value=False).sum())
    st.caption(f"Valori da {lo:.4g} a {hi:.4g} · mediana {values.median():.4g} · "
               f"{passing} su {len(candidates)} candidati · {included.mean():.0%} del campione valido")
    return lo, hi


def range_label(spec):
    lo, hi = spec["bounds"]
    return f"{lo:.4g} – {hi:.4g}"


def inspect(reference, scored, specs, families, numeric, anchor):
    st.markdown("### Distribuzioni")
    by_name = {s["metric"]: s for s in specs}
    labels = reference.Player.astype(str) + " · " + reference.Team.astype(str)
    choices = scored.index.tolist()
    if anchor is not None and anchor.name in labels.index and anchor.name not in choices:
        choices.insert(0, anchor.name)
    selected = st.selectbox("Giocatore in evidenza", choices, format_func=labels.get)
    view = st.radio("Dettaglio", ["Metriche singole", "Famiglie", "Dentro una famiglia"], horizontal=True)
    orientation = st.radio("Scala del grafico", ["Z-score statistico", "Z-score orientato", "Percentile"],
                           horizontal=True)
    raw = pd.DataFrame(index=reference.index)
    reverse = set()
    if view == "Famiglie":
        for family, members in families.items():
            cols = []
            for spec in members:
                v = pd.to_numeric(reference[spec["metric"]], errors="coerce")
                cols.append(v.rank(method="max", pct=True, ascending=spec["direction"] == "min") * 100)
            if cols:
                raw[family] = pd.concat(cols, axis=1).mean(axis=1)
        st.caption("Ogni famiglia è la media dei percentili orientati delle metriche attive disponibili.")
    else:
        if view == "Dentro una famiglia":
            available = [f for f in families if families[f]]
            family = st.selectbox("Famiglia da esplorare", available)
            metrics = [s["metric"] for s in families[family]] if family else []
        else:
            metrics = st.multiselect("Metriche da confrontare", sorted(numeric),
                                     default=[m for m in by_name if m in numeric][:5])
        for m in metrics:
            raw[m] = pd.to_numeric(reference[m], errors="coerce")
        if orientation == "Z-score orientato":
            reverse = set(st.multiselect("Inverti il segno per queste metriche", metrics,
                          default=[m for m in metrics if by_name.get(m, {}).get("direction") == "max"]))
    if raw.empty:
        st.caption("Seleziona almeno una metrica.")
        return
    z = raw.apply(standardize)
    for m in reverse:
        z[m] *= -1
    pct = raw.rank(pct=True, method="max") * 100
    standardized = orientation != "Percentile"
    values = z if standardized else pct
    thresholds = {}
    for m in raw:
        if m not in by_name or view == "Famiglie":
            continue
        v = raw[m].dropna()
        limits = []
        for limit in by_name[m]["bounds"]:
            if standardized and v.std(ddof=0) > 1e-12:
                limits.append((limit-v.mean())/v.std(ddof=0) * (-1 if m in reverse else 1))
            elif not standardized and len(v):
                limits.append(v.le(limit).mean()*100)
        thresholds[m] = limits
    st.caption(f"{len(reference)} giocatori di riferimento · punti grigi per i giocatori, linea grigia per la media, tratteggio azzurro per le soglie. La posizione segue il verso del grafico.")
    for start in range(0, len(raw.columns), 5):
        block = values.iloc[:, start:start+5].dropna(axis=1, how="all")
        if not block.empty:
            st.plotly_chart(distribution_figure(block, labels, selected, standardized=standardized,
                            thresholds=thresholds), use_container_width=True, key=f"finder_plot_{start}")
    if z.isna().all().any():
        st.caption("Z-score non disponibile per le metriche senza variabilità.")
    summary = pd.DataFrame({"Valore": raw.loc[selected], "Media": raw.mean(), "SD": raw.std(ddof=0),
                            "Z orientato" if reverse else "Z": z.loc[selected], "Percentile grezzo": pct.loc[selected],
                            "Posizione": values.rank(ascending=False, method="min").loc[selected],
                            "N": raw.count()})
    if view != "Famiglie":
        summary["Intervallo"] = [range_label(by_name[m]) if m in by_name else "—" for m in raw]
    st.dataframe(summary.round(3), use_container_width=True)
