from pipeline.transform import run_transform
from pipeline.ingest import generate_raw
from pathlib import Path

def test_pipeline(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    date = '2025-01-01'
    generate_raw(date)
    out = run_transform(date)
    assert Path(out).exists()
