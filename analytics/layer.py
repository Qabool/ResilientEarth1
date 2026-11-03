import numpy as np, pandas as pd
from analytics import rainfall as rf
from config.settings import BASE0, BASE1
EMPTY = dict(end_date=pd.NaT, total_7d_mm=np.nan, mean_mm=np.nan, pct=np.nan, percentile=np.nan)

def summarize(df):
    """District summary: 7-day total and anomaly vs baseline. Missing stays NaN, never zero."""
    d = df.dropna(subset=["rain_mm"])
    if d.empty: return EMPTY.copy()
    end = d.date.max(); tot = rf.window_total(df, end, 7)
    an = rf.anomaly(tot, rf.baseline_totals(df, end, 7, BASE0, BASE1)) if not np.isnan(tot) else None
    if an is None: return {**EMPTY, "end_date": end, "total_7d_mm": tot}
    return dict(end_date=end, total_7d_mm=tot, mean_mm=an["mean"], pct=an["pct"] if an["pct"] is not None else np.nan, percentile=an["percentile"])
