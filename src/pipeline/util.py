from pathlib import Path

def ensure_dirs():
    for p in [Path('data/raw'), Path('data/warehouse')]:
        p.mkdir(parents=True, exist_ok=True)
