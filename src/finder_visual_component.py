"""Read-only views of the original Finder scores and threshold decisions."""
import html

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .ui import light_plotly_figure


def violin(values, labels, included, start, end, bounds=(), pins=(), suffix=""):
    """Draw the distribution and stack individual observations at their real x."""
    values = values.dropna().sort_values(kind="stable")
    fig = light_plotly_figure(go.Figure())
    if values.nunique() > 1:
        fig.add_violin(x=values, y=np.zeros(len(values)), orientation="h",
                       width=1.8, points=False, spanmode="hard", hoverinfo="skip",
                       fillcolor="#EAF5FB", line=dict(width=1, color="#B9D5E1"))
    bins = ((values-start) / (end-start) * 55).round()
    groups = values.groupby(bins)
    sizes = groups.transform("size")
    offsets = (groups.cumcount() - (sizes - 1) / 2) * min(.1, 1.5 / sizes.max())
    passed = included.reindex(values.index, fill_value=False)
    pinned = values.index.isin(pins)
    for mask, color, size in [
        (~passed & ~pinned, "#A7B9C4", 5),
        (passed & ~pinned, "#2185B2", 6),
        (pinned, "#303030", 11),
    ]:
        idx = values.index[mask]
        if len(idx):
            fig.add_scatter(x=values.loc[idx], y=offsets.loc[idx], mode="markers",
                            text=labels.loc[idx], marker=dict(size=size, color=color,
                            opacity=.85, line=dict(color="white", width=.6)),
                            hovertemplate="%{text}<br>%{x:.4g}" + suffix + "<extra></extra>")
    for limit in bounds:
        fig.add_vline(x=limit, line_color="#2185B2", line_width=1.5)
    median = float(values.median())
    fig.add_vline(x=median, line_color="#758994", line_dash="dot", line_width=1)
    fig.add_annotation(x=median, y=1, yref="paper", yanchor="bottom", showarrow=False,
                       text=f"Mediana {median:.3g}{suffix}", font=dict(size=11),
                       xanchor="left" if median < (start+end)/2 else "right")
    fig.update_layout(height=168, margin=dict(l=12, r=12, t=24, b=24),
                      showlegend=False, hoverlabel=dict(bgcolor="white", font_color="#303030"))
    fig.update_xaxes(range=[start, end], nticks=5, ticksuffix=suffix, fixedrange=True,
                     showgrid=False, zeroline=False)
    fig.update_yaxes(range=[-1, 1], visible=False, fixedrange=True)
    return fig


def draw(slot, figure, key):
    slot.plotly_chart(figure, key=key, theme=None, use_container_width=True,
                      config={"displayModeBar": False, "scrollZoom": False})


def score_overview(scored, families, weights, criteria):
    """Use the exact columns of the ranked shortlist, including missing values."""
    st.markdown('<div class="finder-section-title">Profilo aggregato</div>', unsafe_allow_html=True)
    labels = scored.Player.astype(str) + " · " + scored.Team.astype(str)
    pins = st.multiselect("Giocatori da evidenziare", scored.index.tolist(),
                          format_func=labels.get, max_selections=4)
    st.caption("Distribuzione dei punteggi dei candidati · punti scuri per i giocatori in evidenza. "
               "I pesi si modificano nelle famiglie sopra.")
    columns = st.columns(2)
    scores = [("Finder Score", "Finder Score"), ("Fit Score", "Fit Score")]
    if scored["Anchor Similarity"].notna().any():
        scores.append(("Anchor Similarity", "Anchor Similarity"))
    scores.extend((family, f"{family} score") for family in families)
    for i, (name, col) in enumerate(scores):
        with columns[i % 2]:
            values = scored[col]
            weight = f"Peso {weights[name]:.1%}" if name in weights else "0 – 100"
            st.markdown(f'<div class="finder-family-title"><span>{html.escape(name)}</span>'
                        f'<span class="finder-family-score">{weight}</span></div>', unsafe_allow_html=True)
            if not values.notna().any():
                st.caption("Nessun dato disponibile.")
                continue
            draw(st, violin(values, labels, values.notna(), 0, 100, pins=pins), f"finder_score_{i}")
            if pins:
                st.caption(" · ".join(f"{scored.at[idx, 'Player']} {values[idx]:.1f}"
                                     if pd.notna(values[idx]) else f"{scored.at[idx, 'Player']} —"
                                     for idx in pins))
    if pins:
        with st.expander("Soglie superate dai giocatori in evidenza"):
            st.caption("Il conteggio mostra quanti candidati rispettano contemporaneamente le soglie "
                       "superate dal giocatore. La graduatoria resta invariata.")
            for idx in pins:
                remaining = pd.Series(True, index=scored.index)
                steps = []
                for spec in criteria:
                    name = spec["metric"]
                    passed = scored[f"pass__{name}"]
                    if passed.at[idx]:
                        before = int(remaining.sum())
                        remaining &= passed
                        lo, hi = spec["bounds"]
                        steps.append((name, f"{lo:.4g} – {hi:.4g}", before, int(remaining.sum())))
                st.write(labels[idx])
                if steps:
                    st.dataframe(pd.DataFrame(steps, columns=["Metrica", "Intervallo", "Prima", "Dopo"]),
                                 hide_index=True, use_container_width=True)
                else:
                    st.caption("Nessuna soglia superata.")
