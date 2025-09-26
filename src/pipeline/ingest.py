from pathlib import Path
import random, csv

DATA_DIR = Path('data/raw')
DATA_DIR.mkdir(parents=True, exist_ok=True)

def generate_raw(date: str):
    out = DATA_DIR / f'events_{date}.csv'
    fields = ['candidate_id','event','value','ts']
    rows = []
    for i in range(1, 201):
        cid = f'C{i:04d}'
        event = random.choice(['view','apply','phone','onsite','offer'])
        value = random.randint(1, 100)
        ts = f'{date} 12:{random.randint(0,59):02d}:00'
        rows.append([cid, event, value, ts])
    with out.open('w', newline='') as f:
        w = csv.writer(f); w.writerow(fields); w.writerows(rows)
    return out
