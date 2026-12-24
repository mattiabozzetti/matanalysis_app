"""Ranking profiles on the same percentile scale as the player cards."""
import html
import textwrap

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from . import gk_scoring, scoring
from .gk_metric_catalog import GK_CARD_GROUPS
from .metric_catalog import CARD_GROUPS
from .ui import light_plotly_figure


def profile_scores(pool, role, mode):
    keeper = role == "GK"
    catalog = GK_CARD_GROUPS if keeper else CARD_GROUPS
    series = gk_scoring.metric_series if keeper else scoring.metric_series
    scores = pd.DataFrame(index=pool.index)
    for name, group in catalog.items():
        parts = []
        for metric in group["metrics"]:
            if keeper and not metric.get("score_include", True):
                continue
            values = series(pool, metric, mode)
            if values.count() < 3:
                continue
            # Same <= convention as percentile_rank, including tied values.
            pct = values.rank(method="max", pct=True) * 100
            parts.append(pct if metric.get("higher_is_better", True) else 100 - pct)
        if parts:
            scores[name] = pd.concat(parts, axis=1).mean(axis=1)
    if not scores.empty and role != "All positions":
        overall = gk_scoring.overall if keeper else lambda row: scoring.role_overall(row, role)
        scores.insert(0, "Overall", scores.apply(overall, axis=1))
    return scores.dropna(axis=1, how="all")


def distribution_figure(scores, players, selected, *, standardized=False, thresholds=None,
                        native_format=None, lower_first=False):
    fig = go.Figure()
    # Native-unit charts have one axis per metric, including percentage rates.
    number_format = {"%": ".1%", "0.00": ".2f", "int": ".0f"}.get(native_format, ".1f")
    hover = "<br>%{y:" + number_format + "}<extra></extra>"
    for i, (name, column) in enumerate(scores.items()):
        values = column.dropna().sort_values()
        if values.empty:
            continue
        width = .1 if standardized else 2.5
        if native_format:
            width = (values.max() - values.min()) / 40 or 1
        bins = (values / width).round()
        groups = values.groupby(bins)
        count = groups.transform("size")
        offset = (groups.cumcount() - (count - 1) / 2) * min(.038, .56 / count.max())
        fig.add_scatter(
            x=i + offset, y=values, mode="markers",
            marker=dict(size=5, color="#8197A6", opacity=.48),
            text=players.loc[values.index],
            hovertemplate="%{text}" + hover,
        )
        avg = values.mean()
        fig.add_shape(type="line", x0=i-.43, x1=i+.43, y0=avg, y1=avg,
                      line=dict(color="#758994", width=1, dash="dot"))
        fig.add_annotation(x=i-.43, y=avg, text=f"Media {avg:{number_format}}", showarrow=False,
                           xanchor="left", yanchor="bottom", bgcolor="white", font=dict(size=11))
        for limit in np.atleast_1d((thresholds or {}).get(name, [])):
            if not np.isfinite(limit):
                continue
            fig.add_shape(type="line", x0=i-.4, x1=i+.4, y0=limit, y1=limit,
                          line=dict(color="#2185B2", width=2, dash="dash"))
        value = column.loc[selected]
        if pd.notna(value):
            rank = 1 + int((values.lt(value) if lower_first else values.gt(value)).sum())
            fig.add_annotation(x=i+.035, y=value, showarrow=False, xanchor="left",
                               text=f"<b>{value:{number_format}}</b><br>{rank}° su {len(values)}",
                               align="left", bgcolor="rgba(255,255,255,.92)", font=dict(size=12))
    fig.add_scatter(x=list(range(len(scores.columns))), y=scores.loc[selected],
                    mode="lines+markers", connectgaps=False,
                    line=dict(color="#2185B2", width=1.5),
                    marker=dict(size=14, color="#2185B2", line=dict(width=2, color="white")),
                    hovertemplate=html.escape(players.loc[selected]) + hover)
    fig = light_plotly_figure(fig)
    fig.update_layout(showlegend=False, height=395, margin=dict(l=40,r=20,t=16,b=55),
                      hoverlabel=dict(bgcolor="white", font_color="#303030"))
    if native_format:
        fig.update_layout(height=310, margin=dict(l=12, r=16, t=26, b=55))
        fig.update_yaxes(tickformat=number_format, fixedrange=True, nticks=6)
    elif standardized:
        fig.update_yaxes(title="Deviazioni standard", rangemode="tozero", fixedrange=True)
    else:
        fig.update_yaxes(range=[-6,106], tickvals=list(range(0,101,20)), fixedrange=True)
    fig.update_xaxes(range=[-.5,len(scores.columns)-.5], fixedrange=True, showgrid=False,
                     zeroline=False, tickvals=list(range(len(scores.columns))),
                     ticktext=["<br>".join(textwrap.wrap(n, 19)) for n in scores])
    return fig
