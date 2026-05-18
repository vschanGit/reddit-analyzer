import streamlit as st
import plotly.express as px
import glob
from analyzer import (
    load_posts,
    score_by_hour,
    score_by_weekday,
    score_by_post_type,
    score_by_flair,
    title_length_vs_score,
)

st.set_page_config(page_title="Reddit Analyzer", layout="wide")
st.title("Reddit Subreddit Analyzer")

# File picker
data_files = glob.glob("data/*.json")

if not data_files:
    st.warning("No data files found. Run collector.py first.")
    st.stop()

selected_file = st.selectbox("Select dataset", data_files)
df = load_posts(selected_file)

st.markdown(f"**{len(df)} posts loaded** from `{selected_file}`")

# Overview
col1, col2, col3 = st.columns(3)
col1.metric("Avg Score", round(df["score"].mean(), 1))
col2.metric("Avg Comments", round(df["num_comments"].mean(), 1))
col3.metric("Total Posts", len(df))

st.divider()

# Charts
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Avg Score by Hour")
    fig = px.bar(score_by_hour(df), x="hour", y="score")
    st.plotly_chart(fig, width="stretch")        # use_container_width ersetzt

with col_b:
    st.subheader("Avg Score by Weekday")
    fig = px.bar(score_by_weekday(df), x="weekday", y="score")
    st.plotly_chart(fig, width="stretch")

col_c, col_d = st.columns(2)

with col_c:
    st.subheader("Post Type Performance")
    fig = px.bar(score_by_post_type(df), x="post_type", y="score")
    st.plotly_chart(fig, width="stretch")

with col_d:
    st.subheader("Flair Performance")
    flair_df = score_by_flair(df)
    if flair_df.empty:
        st.info("No flair data in this subreddit.")
    else:
        fig = px.bar(flair_df, x="flair", y="score")
        st.plotly_chart(fig, width="stretch")

st.subheader("Title Length vs Score")
fig = px.bar(title_length_vs_score(df), x="length_bucket", y="score")
st.plotly_chart(fig, width="stretch")