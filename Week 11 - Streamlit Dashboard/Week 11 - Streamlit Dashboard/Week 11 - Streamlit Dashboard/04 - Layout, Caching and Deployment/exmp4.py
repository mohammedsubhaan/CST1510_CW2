import time
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Week 11 · Topic 4 Console", layout="wide")

st.title("Week 11 · Topic 4 — Layout, Caching and Deployment")

st.sidebar.header("Controls")
region = st.sidebar.selectbox("Region", ["UK", "EU", "US"])
min_issues = st.sidebar.slider("Minimum open issues", 0, 10, 0)
st.sidebar.caption(f"Active region: {region}")

st.header("1. Columns, Tabs & Expander")
left_col, right_col = st.columns(2)
left_col.metric("Online", 11, delta=1)
right_col.metric("Offline", 1, delta=-1)

tab_overview, tab_details = st.tabs(["Overview", "Details"])
with tab_overview:
    st.write("Summary view for the selected region and filters.")
with tab_details:
    st.write("Detailed operational notes and environment info.")

with st.expander("Advanced"):
    st.write("Extra diagnostic options and configuration notes.")

st.header("2. Open Issues by Repository")
repo_df = pd.DataFrame(
    {"open_issues": [4, 1, 9, 2]},
    index=["repo-a", "repo-b", "repo-c", "repo-d"],
)
st.bar_chart(repo_df[repo_df["open_issues"] >= min_issues])

st.header("3. Unique Keys on Identical Buttons")
btn_col_a, btn_col_b = st.columns(2)
with btn_col_a:
    if st.button("Click me", key="btn_left"):
        st.write("Left 'Click me' pressed.")
with btn_col_b:
    if st.button("Click me", key="btn_right"):
        st.write("Right 'Click me' pressed.")

st.header("4. Caching Slow Work with @st.cache_data")

@st.cache_data
def slow_load(rows: int) -> pd.DataFrame:
    time.sleep(1.5)
    return pd.DataFrame({
        "item": [f"host-{i}" for i in range(rows)],
        "latency_ms": [12 + i * 5 for i in range(rows)],
    })

row_count = st.selectbox("Cached dataset size", [3, 5, 8], key="cache_rows")
start_time = time.perf_counter()
cached_df = slow_load(row_count)
elapsed = time.perf_counter() - start_time

st.write(f"Load time for n={row_count}: {elapsed:.3f}s")
st.dataframe(cached_df)
