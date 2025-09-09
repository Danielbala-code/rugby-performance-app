# app.py

import streamlit as st
import pandas as pd

# === Load Data ===
@st.cache_data
def load_data():
    return pd.read_csv("final_player_stats_with_score.csv")

df = load_data()

# === Page Config ===
st.set_page_config(page_title="🏉 Rugby Player Performance Explorer", layout="wide")

st.title("🏉 Rugby Player Performance Explorer")

# === Tabs ===
tab1, tab2 = st.tabs(["📊 Top Player Explorer", "🔎 Player Lookup"])

# === Tab 1: Filter & Show Top Performers ===
with tab1:
    st.header("📊 Top Player Explorer")
    
    # Sidebar Filters
    min_score, max_score = st.slider(
        "Select Performance Score Range:",
        float(df["performance_score"].min()),
        float(df["performance_score"].max()),
        (float(df["performance_score"].min()), float(df["performance_score"].max()))
    )
    
    position_options = df["position"].dropna().unique()
    selected_position = st.selectbox("Select Position:", ["All"] + sorted(position_options.tolist()))
    
    filtered_df = df[(df["performance_score"] >= min_score) & (df["performance_score"] <= max_score)]
    if selected_position != "All":
        filtered_df = filtered_df[filtered_df["position"] == selected_position]

    display_cols = [
        "name", "team", "position", "performance_score",
        "meters_run", "runs", "clean_breaks",
        "offload", "tries", "try_assists",
        "kick_percent_success", "turnovers_conceded",
        "penalties_conceded"
    ]

    st.dataframe(filtered_df[display_cols].sort_values("performance_score", ascending=False).reset_index(drop=True),
                 use_container_width=True)

# === Tab 2: Player Performance Score Lookup ===
with tab2:
    st.header("🔎 Player Performance Lookup")

    player_names = df["name"].dropna().unique().tolist()
    selected_player = st.selectbox("Select Player:", sorted(player_names))

    # Only show team_vs options that match selected player
    team_vs_options = df[df["name"] == selected_player]["team_vs"].dropna().unique()
    selected_opponent = st.selectbox("Select Opponent:", sorted(team_vs_options))

    result = df[(df["name"] == selected_player) & (df["team_vs"] == selected_opponent)]

    if not result.empty:
        score = result["performance_score"].iloc[0]
        st.metric(label=f"{selected_player} vs {selected_opponent}", value=round(score, 2))
    else:
        st.warning("No data found for this player-opponent combo.")
