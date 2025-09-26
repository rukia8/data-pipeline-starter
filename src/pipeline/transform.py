import pandas as pd
from pathlib import Path

RAW_DIR = Path('data/raw')
WH_DIR = Path('data/warehouse')
WH_DIR.mkdir(parents=True, exist_ok=True)

def run_transform(date: str):
    src = RAW_DIR / f'events_{date}.csv'
    df = pd.read_csv(src, parse_dates=['ts'])
    df = df.dropna()
    df['event'] = df['event'].str.lower()
    pivot = (df.pivot_table(index='candidate_id', columns='event', values='value', aggfunc='sum', fill_value=0).reset_index())
    pivot['score'] = pivot.get('offer', 0) * 3 + pivot.get('onsite', 0) * 2 + pivot.get('phone', 0)
    out = WH_DIR / f'candidate_funnel_{date}.parquet'
    pivot.to_parquet(out, index=False)
    return out
