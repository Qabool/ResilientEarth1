"""MODIS NDVI loader. Data produced offline by scripts/extract_ndvi.py (AppEEARS point samples)."""
import os, pandas as pd

def load_ndvi(district):
    p = f"data/processed/ndvi_{district.lower().replace(' ', '_')}.parquet"
    return pd.read_parquet(p) if os.path.exists(p) else None
