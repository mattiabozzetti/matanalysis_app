"""python scripts/import_superettan.py ~/Downloads"""
from pathlib import Path
import sys
import tempfile
import shutil

from update_december22 import rebuild_clusters, add_role_bucket

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data/processed"
POSITIONS = {
    "LWF": "LW", "RWF": "RW", "DMF": "CDM", "LDMF": "LCDM", "RDMF": "RCDM",
    "LCMF": "LCM", "RCMF": "RCM", "CMF": "CM", "AMF": "CAM", "LAMF": "LCAM", "RAMF": "RCAM",
}


def season(root, year):
    t = pd.read_csv(root / f"Superettan_{year}.csv")
    p = pd.read_excel(root / ("Search results-2.xlsx" if year == 2025 else "Search results.xlsx"))
    clubs = p["Squadra entro i parametri stabiliti"]
    if not clubs.isin(t.team).all() or set(clubs) != set(t.team):
        raise ValueError(f"Squadre non coerenti con la stagione {year}")
    if not (t.season.eq(year) & t.competition.eq("Superettan") & t.matches.gt(0)).all() or t.team.duplicated().any():
        raise ValueError(f"Classifica non valida per {year}")
    if not p["Minuti giocati"].gt(0).all() or p[["Goal", "xG"]].isna().any().any():
        raise ValueError(f"Statistiche individuali incomplete per {year}")
    teams = t.rename(columns={
        "team": "Team", "matches": "Matches estimated", "goals_for": "Goals for total",
        "goals_against": "Goals against total", "ppda": "PPDA",
    })[["Team", "Matches estimated", "Goals for total", "Goals against total", "PPDA",
        "position", "points", "expected_points", "wins", "draws", "losses"]].copy()
    teams["Competition"] = "Superettan · Sweden"
    teams["Goals"] = t.goals_for / t.matches
    teams["Goals total derived"] = t.goals_for
    teams["GA per match weighted"] = t.goals_against / t.matches
    teams["Goal difference total"] = t.goals_for - t.goals_against
    teams["Ball possession, %"] = t.possession_pct / 100

    identity = {
        "Giocatore": "Player", "Posizione": "Position",
        "Età": "Age", "Altezza": "Height", "Peso": "Weight", "Passaporto": "Nationality",
        "Minuti giocati": "Minutes played", "Partite disputate": "Matches played",
    }
    players = p[list(identity)].rename(columns=identity)
    players["Position"] = p.Posizione.str.split(",").str[0].str.strip().replace(POSITIONS)
    players["Team"] = clubs
    players["Team_key"] = players.Team
    players["Season_key"] = str(year)
    players["Ball possession, %"] = players.Team.map(teams.set_index("Team")["Ball possession, %"])
    players["team_context_available"] = players["Ball possession, %"].notna()
    players["Goals"] = p.Goal * 90 / p["Minuti giocati"]
    players["xG (expected goals)"] = p.xG * 90 / p["Minuti giocati"]
    players["xGC (xG conversion)"] = p.Goal / p.xG.where(p.xG.gt(0))
    players["xGPG (xG per goal)"] = p.xG / p.Goal.where(p.Goal.gt(0))
    units = players["Minutes played"] / 90
    rates = {
        "Assists": "Assist", "xA": "xA", "Shots": "Tiri", "Goals by head": "Goal di testa",
        "Yellow cards": "Cartellini gialli", "Red cards": "Cartellini rossi",
        "Goals conceded": "Goal subiti", "Shots on target faced": "Tiri subiti",
        "Opponent's shots xG": "xG concessi", "Goals prevented": "Goal evitati",
    }
    for key, source in rates.items():
        players[key] = p[source] / units
    players["Shots saved"] = (p["Tiri subiti"] - p["Goal subiti"]) / units
    players["Shots saved, %"] = p["Parate, %"].where(p["Tiri subiti"].gt(0)) / 100
    players["Goals prevented, %"] = p["Goal evitati"] / p["xG concessi"].replace(0, float("nan"))
    conceded = p["Goal subiti"].where(p["Goal subiti"].gt(0))
    xga = p["xG concessi"].where(p["xG concessi"].gt(0))
    players["xG per goal conceded"] = p["xG concessi"] / conceded
    players["Opponent's xG conversion"] = p["Goal subiti"] / xga
    players["xG per shot saved"] = players["Opponent's shots xG"] / players["Shots saved"].where(players["Shots saved"].gt(0))
    players["GK role"] = "GK"
    players["Goals + Assists"] = players.Goals + players.Assists
    players["xG + xA"] = players["xG (expected goals)"] + players.xA

    volumes = {
        "Passes": "Passaggi", "Passes forward": "Passaggi in avanti",
        "Long passes": "Passaggi lunghi", "Progressive passes": "Passaggi progressivi",
        "Passes into the penalty box": "Passaggi verso l'area di rigore",
        "Crosses": "Cross", "Dribbles": "Dribbling", "Challenges": "Duelli",
        "Air challenges": "Duelli aerei", "Defensive challenges": "Duelli difensivi",
        "Attacking challenges": "Duelli offensivi", "Key passes": "Passaggi chiave",
        "Fouls": "Falli", "Fouls suffered": "Falli subiti", "Tackles": "Contrasti",
        "Interceptions": "Palle intercettate", "Corners": "Calci d'angolo",
        "Free-kick shots": "Punizioni dirette",
    }
    for key, source in volumes.items():
        players[key] = p[source + "/90"]
    ratios = {
        "Passes": ("Passes accurate", "Precisione passaggi"),
        "Passes forward": ("Passes forward accurate", "Precisione passaggi in avanti"),
        "Long passes": ("Long passes accurate", "Precisione lanci lunghi"),
        "Progressive passes": ("Progressive passes accurate", "Precisione passaggi progressivi"),
        "Passes into the penalty box": ("Passes into the penalty box accurate", "Precisione passaggi verso l'area di rigore"),
        "Crosses": ("Crosses accurate", "Precisione cross"),
        "Dribbles": ("Dribbles successful", "Dribbling riusciti"),
        "Challenges": ("Challenges won", "Duelli vinti"),
        "Air challenges": ("Air challenges won", "Duelli aerei vinti"),
        "Defensive challenges": ("Defensive challenges won", "Duelli difensivi vinti"),
        "Attacking challenges": ("Attacking challenges won", "Duelli offensivi vinti"),
        "Shots": ("Shots on target", "Tiri in porta"),
    }
    for attempts, (success, source) in ratios.items():
        rate = p[source + ", %"].where(players[attempts].gt(0)) / 100
        players[success + ", %"] = rate
        players[success] = (players[attempts] * rate).mask(players[attempts].eq(0), 0)
    players["xGPS (xG per shot)"] = p.xG / p.Tiri.where(p.Tiri.gt(0))
    players["Challenges unsuccessful"] = players.Challenges - players["Challenges won"]
    players["Dribbles unsuccessful"] = players.Dribbles - players["Dribbles successful"]
    players["Long pass share"] = players["Long passes"] / players.Passes.where(players.Passes.gt(0))

    # Recover volumes from per-90 rates before computing team percentages.
    keys = list(volumes) + [pair[0] for pair in ratios.values()]
    keys += ["Challenges unsuccessful", "Dribbles unsuccessful"]
    counts = players[keys].mul(units, axis=0)
    counts["Shots"] = p.Tiri
    for key in ["Yellow cards", "Red cards", "Assists"]:
        counts[key] = p[rates[key]]
    players["Long distribution share"] = players["Long pass share"]
    # Provider combines short and medium passes. Use only as an outfield proxy.
    outfield = players.Position.ne("GK")
    players["Short passes"] = p["Passaggi corti / medi /90"].where(outfield)
    players["Short passes accurate, %"] = p["Precisione passaggi corti / medi, %"].where(players["Short passes"].gt(0)) / 100
    players["Short passes accurate"] = players["Short passes"] * players["Short passes accurate, %"]
    players["Passes forward to the final third"] = p["Passaggi nella trequarti/90"]
    players["Passes forward to the final third accurate, %"] = p["Precisione passaggi verso la trequarti, %"].where(p["Passaggi nella trequarti/90"].gt(0)) / 100
    players["Passes forward to the final third accurate"] = players["Passes forward to the final third"] * players["Passes forward to the final third accurate, %"]
    groups = players.groupby("Team")
    teams = teams.set_index("Team")
    matches = teams["Matches estimated"]
    totals = counts.groupby(players.Team).sum(min_count=1)
    teams = teams.join(totals.div(matches, axis=0))
    for attempts, (success, _) in ratios.items():
        teams[success + ", %"] = teams[success] / teams[attempts].where(teams[attempts].gt(0))
    teams["Players in player dataset"] = groups.size()
    teams["Player minutes total"] = groups["Minutes played"].sum()
    teams["GK matches sum"] = players[players.Position.eq("GK")].groupby("Team")["Matches played"].sum()
    for key, source in [("xG", "xG"), ("xA", "xA"), ("Shots", "Tiri"), ("Goals", "Goal"), ("xGA", "xG concessi")]:
        total = p[source].groupby(players.Team).sum(min_count=1)
        teams["Goals total player derived" if key == "Goals" else key + " total derived"] = total
        teams["xGA per match weighted" if key == "xGA" else key + "/team derived"] = total / matches
    for suffix in ["/team derived", " total derived"]:
        teams["xG+xA" + suffix] = teams["xG" + suffix] + teams["xA" + suffix]
    teams["xGD total derived"] = teams["xG total derived"] - teams["xGA total derived"]
    teams["Goals - xG total derived"] = teams["Goals for total"] - teams["xG total derived"]
    teams["Goal overperformance total %"] = teams["Goals - xG total derived"] / teams["xG total derived"].where(teams["xG total derived"].gt(0))
    teams = teams.reset_index()
    for frame in (teams, players):
        frame["Season"], frame["League"], frame["Nation"] = year, "Superettan", "Sweden"
    return teams, players


if __name__ == "__main__":
    seasons = [season(Path(sys.argv[1]), year) for year in (2025, 2026)]
    teams, players = [pd.concat(frames, ignore_index=True) for frames in zip(*seasons)]
    keepers = players.Position.eq("GK")
    originals = {}
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        for kind, rows in [("players", add_role_bucket(players[~keepers])), ("gk", players[keepers]), ("team", teams)]:
            filename = "team_league_base.csv.gz" if kind == "team" else f"{kind}_enriched.csv.gz"
            base = pd.read_csv(OUT / filename, low_memory=False)
            base = base.loc[~(base.League.eq("Superettan") & base.Season.astype(str).isin(["2025", "2026"]))]
            if kind != "team":
                originals[kind] = pd.read_csv(OUT / f"{kind}_enriched_with_clusters.csv.gz", low_memory=False)
                rows = rows.reindex(columns=base.columns)
            pd.concat([base, rows], ignore_index=True).to_csv(stage / filename, index=False, compression={"method": "gzip", "compresslevel": 3})
        rebuild_clusters(stage, originals)
        for kind, minimum in [("players", 600), ("gk", 900)]:
            result = pd.read_csv(stage / f"{kind}_enriched_with_clusters.csv.gz", low_memory=False)
            subset = result[result.League.eq("Superettan")]
            assert len(subset) == (keepers if kind == "gk" else ~keepers).sum()
            assert subset.style_cluster_id.notna().equals(subset["Minutes played"].ge(minimum))
        for file in stage.iterdir():
            shutil.copy2(file, OUT / file.name)
