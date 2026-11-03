# ResilientEarth
Earth System Intelligence for a Resilient Future: Streamlit dashboard for rainfall, flood and agricultural intelligence (Indus Basin pilot).

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
Toggle **Demo Mode** in the sidebar for labelled synthetic sample data. Live rainfall uses NASA POWER (no login).

## Deploy
Push to GitHub, then create the app on Streamlit Community Cloud (main file `app.py`). Add secrets in the app settings; never commit `.streamlit/secrets.toml`.

## Official bulletins (controlled import)
Create `data/reference/official_bulletins.csv`: `date,district,status,source_name,source_url`.

## Status
Done: layout, geography filters, evidence labels, POWER rainfall, anomalies, Mann-Kendall/Sen, Demo Mode, tests.
Next: IMERG, LANCE flood extent, exposure, tehsil boundaries.
Principles: evidence before prediction, validation before probability, transparency before claims.

## Jobs
- Rainfall layer: `python -m scripts.build_rainfall_layer` (weekly GitHub Action `Refresh rainfall layer`; run it once manually after deploying).
- NDVI: `python -m scripts.extract_ndvi` locally with EARTHDATA_USERNAME/EARTHDATA_PASSWORD, then commit `data/processed/ndvi_*.parquet`.
- Bulletins: set `ADMIN_PASSWORD` in Streamlit secrets to enable the import form on the Flood page; commit the downloaded CSV.
- Tests: `python -m pytest` (also run by CI).
