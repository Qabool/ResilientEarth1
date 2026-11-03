import numpy as np
from analytics import layer
from services import sample
from data_connectors import official_bulletins as ob
def test_summarize_sample():
    r = layer.summarize(sample.rainfall("Multan"))
    assert r["total_7d_mm"] >= 0 and not np.isnan(r["percentile"])
def test_summarize_all_missing():
    import pandas as pd
    d = pd.DataFrame({"date": pd.date_range("2024-01-01", periods=10), "rain_mm": np.nan})
    assert np.isnan(layer.summarize(d)["total_7d_mm"])
def test_bulletin_requires_source(tmp_path, monkeypatch):
    monkeypatch.setattr(ob, "PATH", str(tmp_path / "b.csv"))
    assert ob.append_record("2026-11-01", "Multan", "Low", "", "") is not None
    assert ob.append_record("2026-11-01", "Multan", "Low", "FFD", "https://ffd.pmd.gov.pk") is None
    assert ob.latest_status("Multan")["status"] == "Low"
