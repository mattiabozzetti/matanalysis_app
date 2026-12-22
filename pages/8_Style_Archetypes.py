from __future__ import annotations

import html
from pathlib import Path

import textwrap
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.ui import inject_css, light_plotly_figure
from src.archetype_notes import NOTES
from src.competition_utils import is_big_five_mask

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

st.set_page_config(page_title="Style Archetypes", page_icon="🧩", layout="wide")
inject_css()

def _read_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path, low_memory=False)


@st.cache_data(show_spinner="Carico archetipi...")
def load_archetype_data() -> dict[str, pd.DataFrame]:
    return {
        "players": pd.read_csv(PROCESSED / "players_enriched_with_clusters.csv.gz", compression="gzip", low_memory=False) if (PROCESSED / "players_enriched_with_clusters.csv.gz").exists() else pd.DataFrame(),
        "gk": pd.read_csv(PROCESSED / "gk_enriched_with_clusters.csv.gz", compression="gzip", low_memory=False) if (PROCESSED / "gk_enriched_with_clusters.csv.gz").exists() else pd.DataFrame(),
        "profiles": _read_csv(PROCESSED / "style_cluster_profiles.csv"),
        "metrics": _read_csv(PROCESSED / "style_cluster_metric_profiles.csv"),
        "labels": _read_csv(PROCESSED / "style_cluster_labels.csv"),
        "gk_profiles": _read_csv(PROCESSED / "gk_style_cluster_profiles.csv"),
        "gk_metrics": _read_csv(PROCESSED / "gk_style_cluster_metric_profiles.csv"),
        "gk_labels": _read_csv(PROCESSED / "gk_style_cluster_labels.csv"),
    }


def apply_cluster_labels(profile_df: pd.DataFrame, labels_df: pd.DataFrame) -> pd.DataFrame:
    """Overwrite Unlabeled cluster names in profile files with FM-like labels."""
    if profile_df.empty or labels_df.empty or "style_cluster_id" not in profile_df.columns:
        return profile_df

    labels = labels_df.copy()
    keep = [
        c for c in [
            "style_cluster_id",
            "style_cluster_name",
            "style_cluster_short_label",
            "description",
            "style_cluster_description",
        ]
        if c in labels.columns
    ]
    labels = labels[keep].drop_duplicates("style_cluster_id")

    if "description" in labels.columns and "style_cluster_description" not in labels.columns:
        labels = labels.rename(columns={"description": "style_cluster_description"})

    out = profile_df.drop(
        columns=[
            "style_cluster_name",
            "style_cluster_short_label",
            "style_cluster_description",
            "description",
        ],
        errors="ignore",
    ).merge(labels, on="style_cluster_id", how="left")

    # Safe fallback only if a cluster has no label at all.
    if "style_cluster_name" not in out.columns:
        out["style_cluster_name"] = out["style_cluster_id"].astype(str)
    out["style_cluster_name"] = out["style_cluster_name"].fillna(out["style_cluster_id"].astype(str))
    if "style_cluster_short_label" not in out.columns:
        out["style_cluster_short_label"] = out["style_cluster_name"]
    out["style_cluster_short_label"] = out["style_cluster_short_label"].fillna(out["style_cluster_name"])
    if "style_cluster_description" not in out.columns:
        out["style_cluster_description"] = ""
    out["style_cluster_description"] = out["style_cluster_description"].fillna("")

    return out


ID = "style_cluster_id"
ROLES = {"CB": "Difensori centrali", "FB": "Terzini", "MF": "Centrocampisti",
         "AM": "Trequartisti", "W": "Ali", "FW": "Attaccanti", "GK": "Portieri"}


def differences(metrics, selected, names):
    focus = metrics[metrics[ID].eq(selected)].dropna(subset=["z_difference"])
    order = focus.set_index("metric").z_difference.abs().nlargest(7).index[::-1]
    if order.empty:
        st.info("Scarti dal ruolo non disponibili.")
        return
    fig = light_plotly_figure(go.Figure())
    sample = metrics[metrics.metric.isin(order)].dropna(subset=["z_difference"])
    for active, group in sample.groupby(sample[ID].eq(selected)):
        fig.add_scatter(
            x=group.z_difference, y=order.get_indexer(group.metric), mode="markers",
            marker=dict(size=11 if active else 7, color="#2185B2" if active else "#BCCBD3"),
            text=group[ID].map(names), customdata=group[["cluster_median", "role_median"]],
            hovertemplate="%{text}<br>Profilo %{customdata[0]:.2f} · Ruolo %{customdata[1]:.2f}<br>Scarto %{x:+.2f} σ<extra></extra>",
        )
    fig.add_vline(x=0, line_dash="dot", line_color="#758994", line_width=1)
    limit = max(1, sample.z_difference.abs().max()*1.1)
    fig.update_xaxes(range=[-limit,limit], zeroline=False, title="Scarto dalla mediana del ruolo (σ)")
    fig.update_yaxes(tickvals=list(range(len(order))), ticktext=["<br>".join(textwrap.wrap(m, 22)) for m in order],
                     automargin=True, tickfont_size=11, zeroline=False)
    draw(fig)


def draw(fig):
    fig.update_layout(height=390, showlegend=False, margin=dict(t=12,b=45,l=10,r=15),
                      hoverlabel=dict(bgcolor="white",font_color="#303030"))
    st.plotly_chart(fig, theme=None, use_container_width=True, config={"displayModeBar": False})


def style_map(players, selected, names):
    coords = ["style_cluster_x", "style_cluster_y"]
    if not set(coords).issubset(players.columns) or players.dropna(subset=coords).empty:
        st.info("Coordinate non disponibili.")
        return
    fig = light_plotly_figure(go.Figure())
    points = players.dropna(subset=coords)
    for active, group in points.groupby(points[ID].eq(selected)):
        fig.add_trace(go.Scattergl(
            x=group[coords[0]], y=group[coords[1]], mode="markers",
            marker=dict(size=5 if active else 4, color="#2185B2" if active else "#9DAEB9",
                        opacity=.62 if active else .26),
            customdata=group[["Player","Team","Season"]], text=group[ID].map(names),
            hovertemplate="%{customdata[0]} · %{customdata[1]}<br>%{customdata[2]} · %{text}<extra></extra>",
        ))
    fig.update_xaxes(showticklabels=False, zeroline=False)
    fig.update_yaxes(showticklabels=False, zeroline=False)
    draw(fig)


data = load_archetype_data()
st.markdown('<div class="fm-title">Profili di gioco</div>', unsafe_allow_html=True)
left, right = st.columns([1, 2])
role = left.selectbox("Ruolo", list(ROLES), format_func=ROLES.get)
prefix = "gk_" if role == "GK" else ""
profiles = apply_cluster_labels(data[prefix+"profiles"], data[prefix+"labels"])
metrics = data[prefix+"metrics"]
players = data["gk" if prefix else "players"]
if profiles.empty or metrics.empty or ID not in players:
    st.warning("Dati dei profili non disponibili.")
    st.stop()

profiles = profiles[profiles.role_bucket.eq(role)].sort_values(ID)
names = profiles.set_index(ID).style_cluster_name.to_dict()
if not names:
    st.info("Nessun profilo disponibile per il ruolo.")
    st.stop()
players = players[players[ID].isin(names)]
metrics = metrics[metrics[ID].isin(names)]
counts = players[ID].value_counts()
selected = right.selectbox("Profilo di gioco", list(names), key=f"profile_{role}",
                           format_func=lambda k: f"{names[k]} · {counts.get(k, 0) / max(len(players), 1):.1%} del ruolo")
members = players[players[ID].eq(selected)]
note, question = NOTES.get(selected, ("", ""))
st.markdown(f'<div class="arch-hero"><div class="arch-title">{html.escape(names[selected])}</div>'
            f'<div class="arch-subtitle">{html.escape(note)}</div></div>', unsafe_allow_html=True)
if question:
    st.markdown(f"**Da osservare in video**  {question}")
st.caption(f"{len(members)} su {len(players)} osservazioni del ruolo · Tutte le stagioni disponibili. "
           "Uno stesso giocatore può comparire in più stagioni.")

a, b = st.columns(2)
with a:
    st.markdown("### Tratti distintivi")
    st.caption("In azzurro il profilo scelto, in grigio gli altri profili. La linea indica la mediana del ruolo.")
    differences(metrics, selected, names)
with b:
    st.markdown("### Mappa degli stili")
    st.caption("Ogni punto rappresenta un giocatore in una stagione. La vicinanza suggerisce abitudini di gioco simili.")
    style_map(players, selected, names)

with st.expander("Confronta tutte le metriche"):
    st.caption("Lo scarto è la differenza tra le mediane divisa per la deviazione standard del ruolo. "
               "La copertura indica la quota di osservazioni del profilo con dati disponibili.")
    detail = metrics[metrics[ID].eq(selected)].set_index("metric")[
        ["cluster_median", "role_median", "z_difference", "coverage"]].copy()
    detail.columns = ["Profilo", "Ruolo", "Scarto (σ)", "Copertura (%)"]
    detail["Copertura (%)"] *= 100
    detail.index.name = "Metrica"
    st.dataframe(detail.sort_values("Scarto (σ)", key=lambda s:s.abs(), ascending=False).round(2),
                 use_container_width=True)

st.markdown("### Giocatori rappresentativi")
if st.checkbox("Solo Big Five"):
    members = members.loc[is_big_five_mask(members)]
if members.empty:
    st.info("Nessun giocatore disponibile per questa selezione.")
else:
    examples = members.sort_values(["style_cluster_confidence","Minutes played"], ascending=False)
    examples = examples.drop_duplicates(["Player","Team"]).head(10)
    table = examples[["Player","Team","League","Season","Minutes played"]].copy()
    table.columns = ["Giocatore","Squadra","Campionato","Stagione","Minuti"]
    st.dataframe(table, hide_index=True, use_container_width=True)
