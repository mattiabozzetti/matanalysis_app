"""Import the 22 December exports using user-confirmed seasons, then rebuild clusters.
Run from the repository root with python3 scripts/update_december22.py.
Outputs are staged and validated before replacing the app datasets.
"""
from pathlib import Path
import argparse
import zipfile
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from update_midseason import clean, competition

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.role_utils import add_role_bucket
from src.preprocessing import make_team_key
OUT=ROOT/'data/processed'
KEYS=['Season','League','Nation']

def season_for(path):
    _, league, nation, _=competition(path)
    folders={'Romania 23-24':'2023-2024','Romania 24-25':'2024-2025','Romania 25-26':'2025-2026'}
    if path.parent.name in folders:
        return folders[path.parent.name],league,nation
    team='Team statistics' in path.name
    older=path.stem.endswith('-2') if team else path.stem.endswith(('-3','-4'))
    if nation=='Romania': season='2024-2025'
    elif nation=='Uzbekistan': season='2025' if older else '2026'
    elif nation in ('Azerbaijan','France'): season='2025-2026' if older else '2026-2027'
    else: raise ValueError(f'Unmapped file: {path.name}')
    return season,league,nation

def replace_snapshot(old,new):
    old=old.copy();old.Season=old.Season.astype(str)
    tags=pd.MultiIndex.from_frame(new[KEYS].drop_duplicates())
    keep=~pd.MultiIndex.from_frame(old[KEYS]).isin(tags)
    return pd.concat([old.loc[keep],new],ignore_index=True)

def rebuild_clusters(stage, originals):
    for kind,script,prefix in [('players','02_build_style_clusters.py','style'),('gk','03_build_gk_style_clusters.py','gk_style')]:
        # Scripts expect output paths under ROOT when recording their configuration.
        localstage=ROOT/'data'/stage.name
        localstage.mkdir(exist_ok=True)
        try:
            env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
            subprocess.run([sys.executable,str(ROOT/'scripts'/script),'--input',str(stage/f'{kind}_enriched.csv.gz'),'--output-dir',str(localstage),'--fixed-k'],check=True,env=env)
            new=pd.read_csv(localstage/f'{kind}_enriched_with_clusters.csv.gz',low_memory=False)
            old=originals[kind]
            # Match rebuilt cluster IDs by maximum overlap on retained historical rows.
            identity=KEYS+['Team','Player','Minutes played']
            a=old.dropna(subset=['style_cluster_id']).drop_duplicates(identity,keep=False)
            b=new.dropna(subset=['style_cluster_id']).drop_duplicates(identity,keep=False)
            overlap=a[identity+['style_cluster_id']].merge(b[identity+['style_cluster_id']],on=identity,suffixes=('_old','_new'),validate='one_to_one')
            mapping={};matches=[]
            for role in new.style_cluster_role.dropna().unique():
                o=overlap[overlap.style_cluster_id_new.str.startswith(role+'_')]
                table=pd.crosstab(o.style_cluster_id_new,o.style_cluster_id_old)
                rows,cols=linear_sum_assignment(-table.to_numpy())
                for r,c in zip(rows,cols):
                    mapping[table.index[r]]=table.columns[c]
                    matches.append({'new_id':table.index[r],'preserved_id':table.columns[c],'overlap_share':float(table.iloc[r,c]/table.iloc[r].sum())})
            assert set(mapping)==set(new.style_cluster_id.dropna())
            labels=pd.read_csv(OUT/f'{prefix}_cluster_labels.csv').set_index('style_cluster_id')
            new.style_cluster_id=new.style_cluster_id.map(mapping)
            for dest,source in [('style_cluster_name','style_cluster_name'),('style_cluster_short_label','style_cluster_short_label'),('style_cluster_description','description')]:new[dest]=new.style_cluster_id.map(labels[source])
            assert new.loc[new.style_cluster_id.notna(),'style_cluster_name'].notna().all()
            new.to_csv(stage/f'{kind}_enriched_with_clusters.csv.gz',index=False,compression={'method':'gzip','compresslevel':3})
            for f in localstage.glob('*.csv'):
                d=pd.read_csv(f)
                if 'style_cluster_id' in d:d.style_cluster_id=d.style_cluster_id.map(mapping)
                if 'style_cluster_name' in d:d.style_cluster_name=d.style_cluster_id.map(labels.style_cluster_name)
                d.to_csv(stage/f.name,index=False)
            cfg=json.loads((localstage/f'{prefix}_cluster_config.json').read_text());cfg['input']=f'data/processed/{kind}_enriched.csv.gz';cfg['outputs']={k:'data/processed/'+Path(v).name for k,v in cfg['outputs'].items()};cfg['label_alignment']=matches
            (stage/f'{prefix}_cluster_config.json').write_text(json.dumps(cfg,indent=2))
            print('Label alignment:',matches,flush=True)
        finally:shutil.rmtree(localstage)

def import_exports(paths, stage, resolve, raw_root, derive=None):
    frames={'players':[],'gk':[],'teams':[]};manifest=[]
    for path in paths:
        df=clean(pd.read_excel(path));kind='teams' if 'Player' not in df else 'gk' if 'Shots faced' in df else 'players'
        if kind=='teams':df=df[df.Team.notna() & ~df.Team.astype(str).str.startswith('Average per team')].copy()
        else:df=df[df.Player.notna()].copy()
        for k,v in zip(KEYS,resolve(path)):df[k]=v
        if kind=='players':df=df[df.Position.ne('GK')].copy()
        frames[kind].append(df);manifest.append({'file':str(path.relative_to(raw_root)),'kind':kind,'season':df.Season.iloc[0],'rows':len(df)})
    fresh={k:pd.concat(v,ignore_index=True) for k,v in frames.items()}
    teams=fresh['teams'];assert not teams.duplicated(KEYS+['Team']).any()
    teams['Competition']=teams.League+' · '+teams.Nation
    context=teams[KEYS+['Team','Ball possession, %']]
    if derive:
        teams=derive(teams,fresh)
    originals={}
    for kind in ('players','gk'):
        new=fresh[kind].merge(context,on=KEYS+['Team'],how='left',validate='many_to_one')
        missing=new.loc[new['Ball possession, %'].isna(),KEYS+['Team']].drop_duplicates()
        missing.to_csv(stage/f'{kind}_missing_team_context.csv',index=False)
        print('Missing context:',missing.to_dict('records'),flush=True)
        new['Team_key']=new.apply(lambda r:make_team_key(r.Team,nation=r.Nation,league=r.League),axis=1)
        new['Season_key']=new.Season;new['Season_fallback_key']=new.Season.str[:4]
        new['team_context_available']=new['Ball possession, %'].notna();new['_team_merge_direct']=np.where(new['team_context_available'],'both','left_only');new['_team_merge_fallback']='not_needed'
        if kind=='players':
            new=add_role_bucket(new)
            new['Goals + Assists']=pd.to_numeric(new.Goals,errors='coerce')+pd.to_numeric(new.Assists,errors='coerce')
        else:
            def ratio(a,b):return pd.to_numeric(new[a],errors='coerce')/pd.to_numeric(new[b],errors='coerce').replace(0,np.nan)
            new['Goals prevented']=pd.to_numeric(new["Opponent's shots xG"],errors='coerce')-pd.to_numeric(new['Goals conceded'],errors='coerce')
            new['Goals prevented, %']=new['Goals prevented']/pd.to_numeric(new["Opponent's shots xG"],errors='coerce').replace(0,np.nan)
            new['Cross claim rate']=ratio('Successful cross and pass interception attempts',"Opponent's crosses")
            new['Long distribution share']=ratio('Long passes','Passes');new['Open play pass share']=ratio('Open play passes','Passes');new['GK role']='GK'
        old=pd.read_csv(OUT/f'{kind}_enriched_with_clusters.csv.gz',low_memory=False)
        originals[kind]=old
        combined=replace_snapshot(old.drop(columns=[c for c in old if c.startswith('style_cluster_')]),new)
        combined.to_csv(stage/f'{kind}_enriched.csv.gz',index=False,compression={'method':'gzip','compresslevel':3})
        print(kind,'imported',len(new),'combined',len(combined),flush=True)
    teamold=pd.read_csv(OUT/'team_league_base.csv.gz',low_memory=False)
    replace_snapshot(teamold,teams).to_csv(stage/'team_league_base.csv.gz',index=False,compression='gzip')
    rebuild_clusters(stage, originals)
    return manifest

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--romania-zip',type=Path)
    args=parser.parse_args()
    stage=Path(tempfile.mkdtemp(prefix='matanalysis-dec22-'))
    print('Stage:',stage,flush=True)
    paths=sorted((ROOT/'data/raw').glob('22.12.2026*.xlsx'))
    if args.romania_zip:
        paths=[]
        with zipfile.ZipFile(args.romania_zip) as archive:
            for name in archive.namelist():
                parts=Path(name).parts
                if len(parts)!=2 or parts[0] not in {'Romania 23-24','Romania 24-25','Romania 25-26'} or not name.endswith('.xlsx'):
                    continue
                target=ROOT/'data/raw/romania_corrected'/parts[0]/parts[1]
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(archive.read(name))
                paths.append(target)
        if len(paths)!=9:raise ValueError('Expected exactly nine Romanian export files')
    manifest=import_exports(paths,stage,season_for,ROOT/'data/raw')
    manifest_name='romania_corrected_import_manifest.json' if args.romania_zip else 'december22_import_manifest.json'
    (stage/manifest_name).write_text(json.dumps(manifest,indent=2))
    for f in stage.iterdir():shutil.copy2(f,OUT/f.name)
    print('Published validated outputs from',stage,flush=True)

if __name__=='__main__':main()
