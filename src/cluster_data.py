"""Small, read-only roster shared by the style and team views."""
import pandas as pd
import streamlit as st

from .data_loader import PLAYERS_CLUSTERED, _apply_cluster_labels, _add_role_bucket
from .gk_data_loader import GK_CLUSTERED, _apply_gk_cluster_labels

ROSTER_COLUMNS = {
    "Player", "Team", "League", "Nation", "Season", "Position", "Minutes played",
    "style_cluster_id", "style_cluster_confidence", "style_cluster_x", "style_cluster_y",
    "style_cluster_name", "style_cluster_short_label",
}


@st.cache_resource(max_entries=2, show_spinner="Carico i profili di gioco…")
def cluster_players(keeper: bool) -> pd.DataFrame:
    path = GK_CLUSTERED if keeper else PLAYERS_CLUSTERED
    if not path.exists():
        return pd.DataFrame()
    roster = pd.read_csv(path, usecols=ROSTER_COLUMNS.__contains__, dtype={"Season": str})
    if keeper:
        roster = _apply_gk_cluster_labels(roster)
    else:
        roster = _apply_cluster_labels(_add_role_bucket(roster))
    return roster.drop(columns=["style_cluster_description"], errors="ignore")
