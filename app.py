import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="Tennis Development Lab", layout="wide")
st.title("Tennis Development Lab")
st.caption("Entirely fictional demonstration data")

import os
import csv
from pathlib import Path

def private_labels():
    path = os.getenv("TENNIS_PRIVATE_ROSTER")
    if not path:
        return {}
    with open(Path(path), newline="", encoding="utf-8") as f:
        return {r["player_id"]: r["display_name"] for r in csv.DictReader(f)}

labels = private_labels()
if labels:
    st.warning("Private roster enabled. All performance values are simulated, not actual assessments. Do not share this screen.")
df = pd.read_csv(Path(__file__).parent / "data/demo.csv")
player = st.sidebar.selectbox("Player", df.player_id.unique(), format_func=lambda p: labels.get(p,p))
history = df[df.player_id == player].sort_values("month").set_index("month")
domains = ["technical", "tactical", "physical", "mental"]
st.subheader(history.program.iloc[-1])
for col, domain in zip(st.columns(4), domains):
    col.metric(domain.title(), int(history[domain].iloc[-1]), int(history[domain].iloc[-1]-history[domain].iloc[0]))
st.line_chart(history[domains])
st.write("Review priority:", history[domains].iloc[-1].idxmin())
st.download_button("Export history", history.to_csv(), "assessment.csv", "text/csv")
