"""Season-first selectors for the scouting pages."""
import streamlit as st


def season_filter(data, key, *, label="Stagione", collapsed=False, initial=None):
    options = sorted(data.Season.dropna().astype(str).unique(), reverse=True)
    season = st.selectbox(
        label, options, key=key,
        index=options.index(initial) if initial in options else 0,
        label_visibility="collapsed" if collapsed else "visible",
    )
    return season, data.loc[data.Season.astype(str).eq(season)]


def league_filter(label, options, *, key, index=0, **kwargs):
    """Retain the league when a change of season rebuilds the options."""
    previous = st.session_state.get(key)
    if previous in options:
        index = options.index(previous)
    return st.selectbox(label, options, index=index, key=key, **kwargs)
