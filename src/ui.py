from __future__ import annotations

import math
from pathlib import Path

from typing import TYPE_CHECKING

import streamlit as st

if TYPE_CHECKING:
    import plotly.graph_objects as go


def inject_css() -> None:
    styles = "\n".join(Path(__file__).with_name(name).read_text(encoding="utf-8")
                       for name in ("theme.css", "layout.css"))
    st.markdown(f"<style>{styles}</style>", unsafe_allow_html=True)


def pct_color(pct: float) -> str:
    if pct is None or math.isnan(pct):
        return "#C8D2DA"
    if pct >= 90:
        return "#147CA4"
    if pct >= 75:
        return "#278DB8"
    if pct >= 50:
        return "#57A9C9"
    if pct >= 25:
        return "#83C2D8"
    return "#B6D7E3"


def metric_row_html(label: str, value: str, pct: float) -> str:
    pct_txt = "—" if pct is None or math.isnan(pct) else f"{pct:.0f}"
    width = 0 if pct is None or math.isnan(pct) else max(0, min(100, pct))
    color = pct_color(pct)
    return f"""
    <div class="metric-row">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="bar-track"><div class="bar-fill" style="width:{width:.0f}%; background:{color}; color:{color};"></div></div>
        <div class="metric-pct">{pct_txt}</div>
    </div>
    """


def radar_figure(labels: list[str], values: list[float], title: str) -> go.Figure:
    import pandas as pd
    import plotly.graph_objects as go

    clean_values = [0 if pd.isna(v) else float(v) for v in values]
    closed_labels = labels + [labels[0]]
    closed_values = clean_values + [clean_values[0]]

    fig = go.Figure()
    fig.add_trace(
        go.Scatterpolar(
            r=closed_values,
            theta=closed_labels,
            fill="toself",
            line=dict(width=2, color="#278DB8"),
            marker=dict(size=4, color="#278DB8"),
            fillcolor="rgba(39,141,184,0.12)",
            hovertemplate="%{theta}: %{r:.0f}<extra></extra>",
        )
    )
    fig.update_layout(
        title=dict(text=title, x=0.5, font=dict(size=16, color="#303030")),
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(color="#303030"), gridcolor="#E5EBEF"),
            angularaxis=dict(tickfont=dict(color="#303030", size=12), gridcolor="#E5EBEF"),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=38, r=38, t=56, b=38),
        showlegend=False,
        height=430,
    )
    return fig


def light_plotly_figure(fig: go.Figure) -> go.Figure:
    """Apply the app's white report palette to charts built by individual pages."""
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#303030", family="Roboto, Arial, sans-serif"), title_font_color="#303030",
        legend=dict(font=dict(color="#303030")),
    )
    fig.update_xaxes(gridcolor="#E5EBEF", zerolinecolor="#D5DEE5", color="#303030")
    fig.update_yaxes(gridcolor="#E5EBEF", zerolinecolor="#D5DEE5", color="#303030")
    if fig.layout.polar:
        fig.update_layout(
            polar=dict(
                bgcolor="#FFFFFF",
                radialaxis=dict(gridcolor="#E5EBEF", tickfont=dict(color="#303030")),
                angularaxis=dict(gridcolor="#E5EBEF", tickfont=dict(color="#303030")),
            )
        )
    return fig
