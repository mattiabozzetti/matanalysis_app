"""Import the five historical archives and rebuild both cluster datasets."""
from pathlib import Path
import json
import shutil
import sys
import tempfile
import zipfile

import pandas as pd
from update_december22 import OUT, KEYS, competition, import_exports

ARCHIVES = {
    "Ekstraklasa 24-25": ("2024-2025", "PKO BP Ekstraklasa", "Poland"),
    "Ekstraklasa 25-26": ("2025-2026", "PKO BP Ekstraklasa", "Poland"),
    "Ligue 1 23-24": ("2023-2024", "Ligue 1", "France"),
    "Ligue 2 23-24": ("2023-2024", "Ligue 2", "France"),
    "Ligue 2 24-25": ("2024-2025", "Ligue 2", "France"),
}


def resolve(path):
    tag = ARCHIVES[path.parent.name]
    if competition(path)[1:3] != tag[1:]:
        raise ValueError(f"Unexpected competition in {path.name}")
    return tag


def team_metrics(teams, fresh):
    keys = KEYS + ["Team"]
    t = teams.set_index(keys)
    for kind in ("players", "gk"):
        rows = fresh[kind].copy()
        groups = rows.groupby(keys)
        if set(groups.groups) != set(t.index):
            raise ValueError(f"Team mismatch in {kind}: {set(groups.groups) ^ set(t.index)}")
        minutes = rows["Minutes played"]
        if kind == "players":
            t["Players in player dataset"] = groups.size()
            t["Player minutes total"] = groups["Minutes played"].sum()
            for metric, col in [("xG", "xG (expected goals)"), ("Goals", "Goals"), ("Shots", "Shots")]:
                rows["total"] = pd.to_numeric(rows[col], errors="coerce") * minutes / 90
                total = rows.groupby(keys)["total"].sum(min_count=1)
                t["Goals total player derived" if metric == "Goals" else metric+" total derived"] = total
                t[metric+"/team derived"] = total * 900 / t["Player minutes total"]
        else:
            t["GK matches sum"] = groups["Matches played"].sum()
            for metric, col in [("xGA", "Opponent's shots xG"), ("GA", "Goals conceded")]:
                rows["total"] = pd.to_numeric(rows[col], errors="coerce") * minutes / 90
                total = rows.groupby(keys)["total"].sum(min_count=1)
                t[metric+" per match weighted"] = total * 90 / groups["Minutes played"].sum()
    for source, dest in [("OxGPG (opponent's xG per goal)", "xG per goal conceded"),
                         ("OxGPSV (xG per shot saved)", "xG per shot saved"),
                         ("OxGC (opponent's xG conversion)", "Opponent's xG conversion")]:
        fresh["gk"][dest] = fresh["gk"][source]
    return t.reset_index()


def main(folder):
    with tempfile.TemporaryDirectory() as work, tempfile.TemporaryDirectory() as output:
        root, stage = Path(work), Path(output)
        paths = []
        for name in ARCHIVES:
            target = root / name
            target.mkdir()
            with zipfile.ZipFile(folder / (name + ".zip")) as archive:
                files = [n for n in archive.namelist() if Path(n).name == n and n.endswith(".xlsx")]
                if len(set(files)) != 3 or len(files) != 3:
                    raise ValueError(name)
                for file in sorted(files):
                    path = target / file
                    path.write_bytes(archive.read(file))
                    paths.append(path)
        manifest = import_exports(paths, stage, resolve, root, team_metrics)
        for kind, threshold in [("players", 600), ("gk", 900)]:
            data = pd.read_csv(stage / f"{kind}_enriched_with_clusters.csv.gz", low_memory=False)
            for record in manifest:
                if record["kind"] != kind:
                    continue
                tag = ARCHIVES[Path(record["file"]).parent.name]
                rows = data.loc[data[KEYS].eq(list(tag)).all(axis=1)]
                if len(rows) != record["rows"] or rows["Ball possession, %"].isna().any():
                    raise ValueError(tag)
                active = rows["Minutes played"].ge(threshold)
                if not rows.style_cluster_id.notna().equals(active):
                    raise ValueError(f"Check cluster eligibility for {tag}")
                record["clustered"] = int(active.sum())
                record["max_minutes"] = int(rows["Minutes played"].max())
        (stage / "france_poland_import_manifest.json").write_text(json.dumps(manifest, indent=2))
        for file in stage.iterdir():
            shutil.copy2(file, OUT / file.name)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
