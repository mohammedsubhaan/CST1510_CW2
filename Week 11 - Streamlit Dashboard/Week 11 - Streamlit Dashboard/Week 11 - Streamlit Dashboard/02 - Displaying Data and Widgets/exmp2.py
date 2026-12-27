import pandas as pd
import streamlit as st

st.title("Week 11 · Topic 2 — Displaying Data and Widgets")

# --- 1. st.dataframe, st.table, st.metric ---
st.header("1. Server Data & Metrics")

data = [
    {"name": "Web-01", "type": "web", "cpu_load": 45, "open_issues": 0},
    {"name": "DB-Main", "type": "database", "cpu_load": 88, "open_issues": 3},
    {"name": "Cache-01", "type": "cache", "cpu_load": 22, "open_issues": 0},
    {"name": "Auth-02", "type": "web", "cpu_load": 61, "open_issues": 1},
]
df = pd.DataFrame(data)

st.dataframe(df)  # interactive, sortable
st.table(df.head(2))  # static, simpler
st.metric("Devices online", 11, delta=-1)

# --- 2. Status messages based on flagged count ---
st.header("2. Flagged Devices Status")

flagged_count = len(df[df["open_issues"] > 0])
st.metric("Flagged Devices", flagged_count)

if flagged_count == 0:
    st.success("All systems normal")
else:
    st.warning(f"{flagged_count} device(s) need attention")

# --- 3. Slider filtering by numeric threshold ---
st.header("3. Filter by Minimum CPU Load")

min_cpu = st.slider(
    "Minimum CPU Load (%)",
    min_value=0,
    max_value=100,
    value=50,
    key="sec3_min_cpu",
)
high_cpu_df = df[df["cpu_load"] > min_cpu]
st.dataframe(high_cpu_df)

# --- 4. Text input filtering by name (case-insensitive) ---
st.header("4. Search Device by Name")

search_query = st.text_input("Search device name", key="sec4_search_query")

if search_query:
    matched_df = df[df["name"].str.contains(search_query, case=False, na=False)]
else:
    matched_df = df

st.dataframe(matched_df)

# --- 5. multiselect, number_input, line_chart, and bar_chart ---
st.header("5. Sales by City (Line & Bar Charts)")

sales_df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

cities = sorted(sales_df["city"].unique())
chosen_cities = st.multiselect("Cities", cities, default=cities)
minimum_sales = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered_sales = sales_df[
    sales_df["city"].isin(chosen_cities) & (sales_df["sales"] >= minimum_sales)
]
st.metric("Rows shown", len(filtered_sales))

if filtered_sales.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered_sales.set_index("day")["sales"])
    sales_by_city = filtered_sales.groupby("city")["sales"].sum()
    st.bar_chart(sales_by_city)

# --- Topic 2 Challenge: Combined selectbox + slider filter ---
st.header("Topic 2 Challenge: Combined Filter")

device_types = ["all"] + sorted(df["type"].unique())
selected_type = st.selectbox("Device Type", device_types)
challenge_min_cpu = st.slider(
    "Minimum CPU Load (%)",
    min_value=0,
    max_value=100,
    value=30,
    key="challenge_min_cpu",
)

if selected_type == "all":
    combined_filtered = df[df["cpu_load"] >= challenge_min_cpu]
else:
    combined_filtered = df[
        (df["type"] == selected_type) & (df["cpu_load"] >= challenge_min_cpu)
    ]

st.metric("Matching Devices", len(combined_filtered))

if combined_filtered.empty:
    st.warning("No devices match both filters.")
else:
    st.dataframe(combined_filtered)