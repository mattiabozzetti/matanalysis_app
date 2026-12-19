"""Import the December 2026 competition exports into the historical datasets.

The input is organised by competition, not by player type. Team statistics
are read from the per-90 exports.
"""
from pathlib import Path
import re
import sys
import unicodedata
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.preprocessing import make_team_key
from src.role_utils import add_role_bucket

SOURCE = ROOT / 'Dataset da aggiornare'
OUT = ROOT / 'data/processed'
CALENDAR = {'Argentina','Brazil','Chile','China','Colombia','Ecuador','Finland','Georgia','Japan','Norway','Paraguay','Peru','South Korea','Sweden','United States','Uruguay','Venezuela'}
LEAGUES = {
 'Austria. Bundesliga':'Austria Bundesliga', 'Brazil. Brasileiro Serie B':'Brasileiro Serie B',
 'Bulgaria First League':'First League', 'China. Super League':'CSL', 'Croatia. 1. HNL':'1.HNL',
 'Czech Republic. Chance Liga':'Fortuna League', 'Egypt. Premier League':'Egyptian Premier League',
 'Germany. 2. Bundesliga':'2.Bundesliga', 'Greece. Super League':'Stoiximan Super League',
 'Netherlands. Eredivisie':'Eredivise', 'Qatar. Stars League':'Qatar Stars League',
 'Romania. Superliga':'Romania Superliga', 'Saudi Arabia. Division 1':'Saudi First Division',
 'Saudi Arabia. Pro League':'Saudi Pro League', 'Scotland. Premier League':'Scottish Premier League',
 'Serbia. Super Liga':'Super Lig', 'Tunisia. Ligue 1':'Tunisia Ligue 1',
 'Turkey. Super Lig':'Turkish Super Lig', 'Liga Portugal 2':'Liga Portugal 2',
}
NATIONS = {'Brazil':'Brasil','United States':'USA','United Arab Emirates':'UAE'}
ALIASES = {'Headed goals':'Goals by head','Uncontested progressive passes':'Progressive open passes',
 'Ball losses':'Lost balls','Ball losses in own half':'Lost balls in own half',
 'Ball losses after passes':'Lost balls after passes','Aerial challenges':'Air challenges',
 'Aerial challenges won, %':'Air challenges won, %','Aerial challenges won':'Air challenges won',
 "OxG (opponent's xG)":"Opponent's shots xG", "OxGPS (opponent's xG per shot)":"xG per opponent's shot"}

def competition(path):
    s = unicodedata.normalize('NFKD', path.name.split(' - ')[1]).encode('ascii','ignore').decode()
    s = re.sub(r' _gk\.xlsx$', '', s)
    if s == 'Bulgaria First League': country, name = 'Bulgaria', 'First League'
    elif s == 'Liga Portugal 2': country, name = 'Portugal', s
    else: country, name = s.split('. ', 1)
    league = LEAGUES.get(s, name)
    season = '2025' if '_2025' in path.stem else ('2026' if country in CALENDAR else '2026-2027')
    return season, league, NATIONS.get(country, country), s

def clean(frame):
    frame = frame.replace({'-': np.nan, '': np.nan})
    return frame.rename(columns={k:v for k,v in ALIASES.items() if k in frame and v not in frame})

def key(s):
    return str(s).strip()

def main():
    team_frames=[]
    seen={}
    for path in sorted((SOURCE/'Teams p90').glob('*.xlsx')):
        season, league, nation, comp = competition(path)
        frame=clean(pd.read_excel(path))
        frame=frame[frame['Team'].notna() & ~frame['Team'].astype(str).str.startswith('Average per team')].copy()
        tag=(season,league,nation)
        if tag in seen:
            if not frame.equals(seen[tag]): raise ValueError(f'Conflicting duplicate team files: {tag}')
            continue
        seen[tag]=frame.copy()
        frame['Season'],frame['League'],frame['Nation']=season,league,nation
        team_frames.append(frame)
    teams=pd.concat(team_frames,ignore_index=True)
    context=teams[['Season','League','Nation','Team','Ball possession, %']].copy()
    context['Team_key']=context.apply(lambda r:make_team_key(r.Team,nation=r.Nation,league=r.League),axis=1)
    if context.duplicated(['Season','League','Nation','Team_key']).any(): raise ValueError('Duplicate team context')
    historical_team=pd.read_csv(OUT/'team_league_base.csv.gz',low_memory=False)
    for folder in ['Players','Goalkeepers']:
        assert (SOURCE/folder).is_dir()
    grouped={'players':[], 'gk':[]}
    for path in sorted(list((SOURCE/'Players').glob('*.xlsx'))+list((SOURCE/'Goalkeepers').glob('*.xlsx'))):
        season,league,nation,comp=competition(path)
        frame=clean(pd.read_excel(path))
        kind='players' if 'Position' in frame else 'gk'
        frame['Season'],frame['League'],frame['Nation']=season,league,nation
        grouped[kind].append(frame)
    for kind in grouped:
        new=pd.concat(grouped[kind],ignore_index=True)
        new['Team_key']=new.apply(lambda r:make_team_key(r.Team,nation=r.Nation,league=r.League),axis=1)
        # The Chile 2025 exports can use the historical 2025 team context.
        oldctx=historical_team[['Season','League','Nation','Team','Ball possession, %']].copy()
        oldctx['Season']=oldctx['Season'].astype(str)
        oldctx['Team_key']=oldctx.apply(lambda r:make_team_key(r.Team,nation=r.Nation,league=r.League),axis=1)
        oldctx=oldctx.drop_duplicates(['Season','League','Nation','Team_key'])
        contexts=pd.concat([context,oldctx],ignore_index=True).drop_duplicates(['Season','League','Nation','Team_key'])
        new=new.merge(contexts.drop(columns='Team'),on=['Season','League','Nation','Team_key'],how='left',validate='many_to_one')
        new['Season_key']=new.Season
        new['Season_fallback_key']=new.Season.str[:4]
        new['_team_merge_direct']=np.where(new['Ball possession, %'].notna(),'both','left_only')
        new['_team_merge_fallback']='not_needed'
        new['team_context_available']=new['Ball possession, %'].notna()
        if kind=='players':
            new=add_role_bucket(new)
            new['Goals + Assists']=pd.to_numeric(new.Goals,errors='coerce')+pd.to_numeric(new.Assists,errors='coerce')
        else:
            x=pd.to_numeric(new.get("Opponent's shots xG"),errors='coerce')
            goals=pd.to_numeric(new['Goals conceded'],errors='coerce')
            new['Goals prevented']=x-goals
            new['Goals prevented, %']=(x-goals)/x.replace(0,np.nan)
            def ratio(a,b): return pd.to_numeric(new[a],errors='coerce')/pd.to_numeric(new[b],errors='coerce').replace(0,np.nan)
            new['Cross claim rate']=ratio('Successful cross and pass interception attempts',"Opponent's crosses")
            new['Long distribution share']=ratio('Long passes','Passes')
            new['Open play pass share']=ratio('Open play passes','Passes')
            new['GK role']='GK'
        old=pd.read_csv(OUT/f'{kind}_enriched_with_clusters.csv.gz',low_memory=False)
        old=old.drop(columns=[c for c in old if c.startswith('style_cluster_')],errors='ignore')
        old.Season=old.Season.astype(str)
        # Replace complete competition snapshots, retaining all other historical seasons.
        tags=new[['Season','League','Nation']].drop_duplicates().assign(_replace=True)
        old=old.merge(tags,on=['Season','League','Nation'],how='left')
        old=old[old['_replace'].isna()].drop(columns='_replace')
        combined=pd.concat([old,new],ignore_index=True)
        combined.to_csv(OUT/f'{kind}_enriched.csv.gz',index=False,compression='gzip')
        print(kind,'new',len(new),'missing team context',int((~new.team_context_available).sum()),'total',len(combined))
        print(new.loc[~new.team_context_available,['Season','League','Nation','Team']].drop_duplicates().to_string(index=False))
    # Refresh provider per-90 columns while retaining existing derived totals.
    team_keys=['Season','League','Nation','Team']
    historical_team.Season=historical_team.Season.astype(str)
    historical_team=historical_team[historical_team.Team.notna() & ~historical_team.Team.astype(str).str.startswith('Average per team')]
    existing=historical_team.set_index(team_keys)
    slim=teams.copy()
    slim['Competition']=slim.League+' · '+slim.Nation
    fresh=slim.set_index(team_keys)
    existing=existing.reindex(existing.index.union(fresh.index,sort=False))
    for col in fresh.columns:
        if col not in existing.columns:
            existing[col]=np.nan
        existing.loc[fresh.index,col]=fresh[col]
    existing.reset_index().to_csv(OUT/'team_league_base.csv.gz',index=False,compression='gzip')
    print('teams imported',len(slim))

if __name__=='__main__': main()
