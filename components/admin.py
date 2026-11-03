import datetime as dt, streamlit as st
from data_connectors import official_bulletins as ob

def bulletin_panel(district_names):
    try: pw = st.secrets.get("ADMIN_PASSWORD")
    except Exception: pw = None
    with st.expander("Import official bulletin (admin)"):
        if not pw:
            st.info("Set ADMIN_PASSWORD in Streamlit secrets to enable imports.")
        elif st.text_input("Admin password", type="password") == pw:
            with st.form("bulletin"):
                d = st.date_input("Bulletin date", dt.date.today())
                dist = st.selectbox("District", ["All"] + district_names)
                status = st.selectbox("Official status", ob.STATUSES)
                name = st.text_input("Source name (e.g. FFD Lahore bulletin)")
                url = st.text_input("Source URL")
                if st.form_submit_button("Save"):
                    err = ob.append_record(d, dist, status, name, url)
                    st.error(err) if err else st.success("Saved.")
            st.warning("Streamlit Cloud storage is temporary. Download the CSV and commit it to data/reference/ on GitHub.")
            st.download_button("Download bulletins CSV", ob.read_all().to_csv(index=False), "official_bulletins.csv")
