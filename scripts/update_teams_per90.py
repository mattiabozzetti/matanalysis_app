"""Merge the supplied per-90 team exports and refresh player team possession."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from update_midseason import SOURCE, OUT, clean, competition

KEYS = ['Season', 'League', 'Nation', 'Team']

def main():
    frames, seen = [], set()
    for path in sorted((SOURCE / 'Teams p90').glob('*.xlsx')):
        season, league, nation, _ = competition(path)
        tag = (season, league, nation)
        if tag in seen:
            raise ValueError(f'Duplicate competition: {tag}')
        seen.add(tag)
        frame = clean(pd.read_excel(path))
        frame = frame[frame['Team'].notna() & ~frame['Team'].astype(str).str.startswith('Average per team')].copy()
        frame['Season'], frame['League'], frame['Nation'] = tag
        frames.append(frame)
    if not frames:
        raise FileNotFoundError('No team exports in Dataset da aggiornare/Teams p90')
    teams = pd.concat(frames, ignore_index=True)
    if teams.duplicated(KEYS).any():
        raise ValueError('Duplicate team keys in per-90 exports')
    for col in teams.columns.difference(KEYS):
        teams[col] = pd.to_numeric(teams[col], errors='coerce')
    teams['Competition'] = teams.League + ' · ' + teams.Nation
    base_path = OUT / 'team_league_base.csv.gz'
    base = pd.read_csv(base_path, low_memory=False)
    base['Season'] = base['Season'].astype(str)
    base = base[base['Team'].notna() & ~base['Team'].astype(str).str.startswith('Average per team')].copy()
    if base.duplicated(KEYS).any():
        raise ValueError('Duplicate team keys in existing team dataset')
    # Retain derived historical fields and total goals from the earlier total export.
    old = base.set_index(KEYS)
    fresh = teams.set_index(KEYS)
    common = fresh.index.intersection(old.index)
    existing = old.reindex(old.index.union(fresh.index, sort=False))
    for col in fresh.columns:
        if col not in existing.columns:
            existing[col] = np.nan
        existing.loc[fresh.index, col] = fresh[col]
    result = existing.reset_index()
    result.to_csv(base_path, index=False, compression='gzip')
    print(f'Team exports: {len(teams)} teams, {len(common)} matched existing rows, {len(teams)-len(common)} new rows')
    # Clustering uses raw style metrics, not possession, so its assignments stay unchanged.
    context = teams[KEYS + ['Ball possession, %']]
    for kind in ('players', 'gk'):
        for suffix in ('', '_with_clusters'):
            path = OUT / f'{kind}_enriched{suffix}.csv.gz'
            data = pd.read_csv(path, low_memory=False)
            data['Season'] = data['Season'].astype(str)
            joined = data[KEYS].merge(context, on=KEYS, how='left', validate='many_to_one')
            value = joined['Ball possession, %']
            matched = value.notna().to_numpy()
            before = data['Ball possession, %'].notna()
            data.loc[matched, 'Ball possession, %'] = value[matched].to_numpy()
            data.loc[matched, 'team_context_available'] = True
            data.loc[matched, '_team_merge_direct'] = 'both'
            data.to_csv(path, index=False, compression='gzip')
            print(f'{kind}{suffix}: {matched.sum()} matched; {int((~before & matched).sum())} newly supplied possession values')

if __name__ == '__main__':
    main()
