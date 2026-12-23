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


def threshold_input(reference, metric, default, key):
    values = pd.to_numeric(reference[metric], errors="coerce").dropna()
    unit = st.selectbox(f"Scala · {metric}", ["Valore", "Z-score", "Percentile"],
                        key="scale_" + key, label_visibility="collapsed")
    options = dict(label_visibility="collapsed", key=f"{key}_{unit}")
    if unit == "Z-score":
        sd = values.std(ddof=0)
        if pd.isna(sd) or sd <= 1e-12:
            st.caption("Nessuna variabilità. Seleziona un’altra scala.")
            return None
        z = st.number_input(f"SD · {metric}", value=round(float((default-values.mean())/sd), 2),
                            step=.1, **options)
        return float(values.mean() + z * sd)
    if unit == "Percentile":
        q = st.number_input(f"Percentile · {metric}", 0., 100., float(round(values.le(default).mean()*100)),
                            step=1., **options)
        return float(values.quantile(q/100))
    return st.number_input(f"Soglia · {metric}", value=float(round(default, 3)),
                           step=.01 if abs(default) < 3 else .1, format="%.3f", **options)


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
        limit = by_name[m]["threshold"]
        v = raw[m].dropna()
        if standardized and v.std(ddof=0) > 1e-12:
            thresholds[m] = (limit-v.mean())/v.std(ddof=0) * (-1 if m in reverse else 1)
        elif not standardized and len(v):
            thresholds[m] = v.le(limit).mean()*100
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
        summary["Soglia grezza"] = [("≥ " if by_name[m]["direction"] == "min" else "≤ ") +
                                   f"{by_name[m]['threshold']:.3f}" if m in by_name else "—" for m in raw]
    st.dataframe(summary.round(3), use_container_width=True)
