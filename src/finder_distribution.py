"""Finder thresholds and graphics use the same unfiltered reference population."""
import numpy as np
import pandas as pd
import streamlit as st

from .ranking_distribution import distribution_figure


def standardize(values):
    sd = values.std(ddof=0)
    if pd.isna(sd) or sd <= 1e-12:
        return values * np.nan
    return (values - values.mean()) / sd


def threshold_input(reference, candidates, metric, default, direction, key):
    values = pd.to_numeric(reference[metric], errors="coerce").replace([np.inf, -np.inf], np.nan).dropna()
    if values.empty:
        st.caption("Nessun dato disponibile.")
        return None
    low, high = float(values.min()), float(values.max())
    if low == high:
        st.caption(f"Valore unico nel campione · {low:g}")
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
    counts, edges = np.histogram(axis, bins=48, range=(start,end))
    hits, _ = np.histogram(axis[included], bins=edges)
    bars = []
    for i, (n, hit) in enumerate(zip(counts, hits)):
        for count, color in [(n, "#dce5eb"), (hit, "#2185b2")]:
            if count:
                height = max(2, 72*count/counts.max())
                bars.append(f'<rect x="{i*10+1}" y="{74-height}" width="8" height="{height}" fill="{color}"/>')
    chart.html('<svg width="100%" height="76" viewBox="0 0 480 76" preserveAspectRatio="none" '
                   'role="img" aria-label="Distribuzione del campione">' + ''.join(bars) + '</svg>')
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
