"""Confronti continui tra profili di squadra, senza assegnazioni di gruppo."""
import numpy as np
import pandas as pd
import streamlit as st

from .league_style import TEAM_LEAGUE_BASE
from .ranking_distribution import distribution_figure, profile_scores
from .team_scouting import build_team_profiles, load_team_scouting_base

KEY = ["Team", "League", "Nation"]
STYLE = {
    "Control": "Controllo", "Progression": "Progressione",
    "Directness": "Gioco diretto", "Width / Crossing": "Ampiezza e cross",
    "Pressing / Regain": "Pressione e recuperi", "Physicality": "Duelli e contrasti",
    "Technical Security": "Sicurezza tecnica", "Chaos / Risk": "Rischio e perdite",
}
DIMENSIONS = {**STYLE, "Expected Performance": "Rendimento atteso",
              "Effective Performance": "Rendimento effettivo"}


def contexts(season, mode="Raw"):
    return _contexts(season, mode, TEAM_LEAGUE_BASE.stat().st_mtime_ns)


@st.cache_data(max_entries=3, show_spinner=False)
def _contexts(season, mode, modified_ns):
    base = load_team_scouting_base()
    data = build_team_profiles(base, season=season, competition=None, mode=mode)
    cols = KEY + ["Competition", *DIMENSIONS]
    if data.empty:
        return pd.DataFrame(columns=cols)
    valid = data.groupby("Competition").Team.transform("size").ge(2)
    return data.loc[valid, cols].reset_index(drop=True)


def team_ids(players, profiles):
    lookup = pd.MultiIndex.from_frame(profiles[KEY])
    ids = lookup.get_indexer(pd.MultiIndex.from_frame(players[KEY]))
    return pd.Series(ids, index=players.index).replace(-1, np.nan)


def similarity(profiles, target):
    gaps = profiles[list(STYLE)].sub(profiles.loc[target, list(STYLE)].astype(float)).abs()
    return (100 - gaps.mean(axis=1)).where(gaps.count(axis=1) >= 6)


def describe(teams, selected):
    values = teams[list(STYLE)]
    diff = (values.loc[selected] - values.mean()).dropna()
    if diff.empty:
        return "Dati di stile insufficienti."
    # Describe only the dimensions observed, without inferring formation or intent.
    traits = {
        "Control": ("Mostra un controllo del pallone superiore alla media", "Ha un indice di controllo del pallone contenuto"),
        "Progression": ("Si distingue nella progressione verso la porta avversaria", "La progressione verso le zone avanzate è meno marcata"),
        "Directness": ("Ricorre spesso a soluzioni dirette", "Ricorre poco al gioco diretto"),
        "Width / Crossing": ("Il gioco sugli esterni e i cross hanno un peso rilevante", "Il peso dei cross e del gioco in ampiezza è contenuto"),
        "Pressing / Regain": ("Pressione e recuperi spiccano nel confronto con le avversarie", "L’indice di pressione e riconquista è sotto la media"),
        "Physicality": ("È molto coinvolta in duelli e contrasti", "Il coinvolgimento in duelli e contrasti è limitato"),
        "Technical Security": ("Si distingue per sicurezza nella gestione del pallone", "Mostra minore sicurezza nella gestione del pallone"),
        "Chaos / Risk": ("L’indice di rischio e perdite è elevato", "L’indice di rischio e perdite è contenuto"),
    }
    phrases = []
    for k in diff.abs().nlargest(3).index:
        if abs(diff[k]) >= 5:
            phrase = traits[k][0 if diff[k] > 0 else 1]
            phrases.append(f"{phrase} ({diff[k]:+.0f} punti rispetto alla media del campionato)")
    return ". ".join(phrases) + "." if phrases else "Tutti gli indici disponibili sono entro cinque punti dalla media."


def profile_chart(teams, selected, key):
    st.write(describe(teams, selected))
    st.caption("Indici 0–100 rispetto al campionato. Un valore alto indica maggiore presenza della caratteristica.")
    cols = st.multiselect("Dimensioni da confrontare", list(DIMENSIONS), default=list(STYLE)[:5],
                          format_func=DIMENSIONS.get, key=key)
    for start in range(0, len(cols), 5):
        scores = teams[cols[start:start+5]].rename(columns=DIMENSIONS).dropna(axis=1, how="all")
        if not scores.empty:
            st.plotly_chart(distribution_figure(scores, teams.Team, selected), use_container_width=True,
                            key=f"{key}_{start}")


def destination(profiles, origin, key):
    names = profiles.Team + " · " + profiles.Competition
    options = names.drop(origin).sort_values() if origin is not None else names.sort_values()
    choice = st.selectbox("Squadra di destinazione", options.tolist(), index=None,
                          placeholder="Cerca squadra o campionato", key=f"{key}_{len(options)}")
    return options.index[options.eq(choice)][0] if choice in options.values else None


def comparison(profiles, origin, target):
    score = similarity(profiles, target).loc[origin]
    if pd.isna(score):
        st.info("Servono almeno sei dimensioni comuni per confrontare i contesti.")
        return
    st.metric("Somiglianza dei contesti", f"{score:.1f} / 100")
    st.caption("100 meno lo scarto medio assoluto tra gli indici di stile nei rispettivi campionati. Misura il cambio di contesto, non il successo del trasferimento.")
    pair = profiles.loc[[origin, target], list(STYLE)].T.rename(index=STYLE)
    pair.columns = ["Origine", "Destinazione"]
    pair["Differenza"] = pair.Destinazione - pair.Origine
    st.dataframe(pair.round(1), use_container_width=True)


def role_fit(players, player, role, minutes, mode, target):
    """Compare with the observed role profile, using one season-wide scale."""
    eligible = players["Role bucket"].eq(role) & players["Minutes played"].ge(minutes)
    same_team = players[KEY].eq(target[KEY], axis="columns").all(axis=1)
    peers = players.index[eligible & same_team]
    st.markdown("#### Team Fit · confronto per ruolo")
    if len(peers) < 2:
        st.caption("Servono almeno due giocatori del ruolo nella squadra di destinazione con i minuti selezionati.")
        return
    pool = players.loc[eligible]
    scores = profile_scores(pool, role, mode).drop(columns="Overall", errors="ignore")
    if player.name in scores.index:
        current = scores.loc[player.name]
    else:
        from .scoring import all_group_scores
        current = pd.Series(all_group_scores(player, pool, mode))
    median = scores.loc[peers].median().rename("Mediana squadra")
    table = pd.concat([current.rename("Giocatore"), median], axis=1).dropna()
    if table.empty:
        st.caption("Nessuna dimensione confrontabile.")
        return
    table["Scarto"] = table["Giocatore"] - table["Mediana squadra"]
    st.caption(f"{len(peers)} giocatori {role} nella squadra di destinazione · almeno {minutes} minuti. "
               f"Percentili calcolati sui {len(pool)} pari ruolo di tutti i campionati della stagione. "
               "Lo scarto indica quanto il giocatore si discosta dal profilo osservato in rosa.")
    st.dataframe(table.round(1), use_container_width=True)


def player_context(player, season, mode, reference, players, role, minutes):
    profiles = contexts(season, mode)
    origin = team_ids(player.to_frame().T, profiles).iloc[0]
    st.markdown("### Contesto di squadra")
    if pd.isna(origin):
        st.caption("Profilo della squadra non disponibile per questa stagione.")
        return reference
    origin = int(origin)
    league = profiles.loc[origin, "Competition"]
    peers = profiles[profiles.Competition.eq(league)]
    with st.expander(f"{player['Team']} · {league}", expanded=True):
        profile_chart(peers, origin, "card_dimensions")
        target = destination(profiles, origin, "card_target")
        if target is not None:
            comparison(profiles, origin, target)
            role_fit(players, player, role, minutes, mode, profiles.loc[target])
        if st.checkbox("Calcola i percentili solo tra giocatori in contesti simili"):
            cutoff = st.slider("Somiglianza minima del contesto", 0, 100, 80)
            ids = team_ids(reference, profiles)
            subset = reference.loc[ids.map(similarity(profiles, origin)).ge(cutoff)]
            if subset.empty:
                st.warning("Nessun confronto disponibile. Riduci la soglia per calcolare i percentili.")
                st.stop()
            st.caption(f"Confronto attivo su {len(subset)} giocatori del gruppo di riferimento.")
            return subset
    return reference


def filter_context(pool, season):
    with st.expander("Contesto tattico della squadra"):
        keys = st.multiselect("Indici di squadra", list(STYLE), format_func=STYLE.get)
        use_target = st.checkbox("Filtra per somiglianza con una squadra di destinazione")
        if not keys and not use_target:
            return pool
        profiles = contexts(season)
        ids = team_ids(pool, profiles)
        keep = ids.notna()
        st.caption("Indici grezzi relativi al campionato di origine. I filtri agiscono solo sui candidati.")
        for k in keys:
            low, high = st.slider(STYLE[k], 0, 100, (60, 100))
            keep &= ids.map(profiles[k]).between(low, high)
        if use_target:
            target = destination(profiles, None, "finder_target")
            if target is not None:
                cutoff = st.slider("Somiglianza minima", 0, 100, 80)
                keep &= ids.map(similarity(profiles, target)).ge(cutoff)
            elif not keys:
                return pool
        return pool.loc[keep]
