"""Interactive progressive filtering on the Finder's existing candidate pool."""
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit.components.v1 as components

_component = components.declare_component("finder_visual", path=str(Path(__file__).parent / "finder_visual"))


def payload(pool, families, season, role):
    specs = {spec["metric"]: spec for family in families.values() for spec in family["metrics"]}
    metrics = {}
    values = {}
    for name, spec in specs.items():
        if name not in pool:
            continue
        column = pd.to_numeric(pool[name], errors="coerce").replace([np.inf, -np.inf], np.nan)
        if column.nunique() < 2:
            continue
        pct = name.endswith("%")
        if pct:
            column = column * 100
        values[name] = column.round(4)
        metrics[name] = {"low": spec["direction"] == "max", "pct": pct}
    fields = ["Player", "Team", "League", "Position", "Age", "Minutes played", "style_cluster_name"]
    frame = pd.concat([pool.reindex(columns=fields), pd.DataFrame(values, index=pool.index)], axis=1)
    return dict(rows=frame.astype(object).where(frame.notna(), None).to_dict("records"),
                metrics=metrics, season=str(season), role=role)


def render(pool, families, season, role):
    _component(**payload(pool, families, season, role), key="finder_visual", default=None)
