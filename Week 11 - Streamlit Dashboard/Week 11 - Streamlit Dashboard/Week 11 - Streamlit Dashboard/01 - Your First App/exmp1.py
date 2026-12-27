import streamlit as st

st.set_page_config(page_title="Week 11 · Topic 1 - Your First App", layout="wide")

# ==========================================
# 1. st.title, st.write - the basics
# ==========================================
st.title("System Health Monitor")
st.write("Welcome to the live operations dashboard.")
st.write("All primary services are currently reporting nominal status.")

st.divider()

# ==========================================
# 2. Top-to-bottom element ordering
# ==========================================
st.header("Top-to-Bottom Ordering")
st.write("First line")
st.write("Second line")
st.write("Third line")

st.divider()

# ==========================================
# 3. The rerun model & slider
# ==========================================
st.header("Slider Demo (Rerun Model)")
slider_val = st.slider("Select a value", min_value=0, max_value=100, value=50)
st.write("Current slider value:", slider_val)

st.divider()

# ==========================================
# 4. Plain variables vs. st.session_state
# ==========================================
st.header("Dual Counter Console")

if "count" not in st.session_state:
    st.session_state.count = 0

if "decrement_count" not in st.session_state:
    st.session_state.decrement_count = 0

if st.button("Add one"):
    st.session_state.count += 1
st.write("Total Incremented:", st.session_state.count)

if st.button("Subtract one"):
    st.session_state.decrement_count -= 1
st.write("Total Decremented:", st.session_state.decrement_count)

st.divider()

# ==========================================
# 5. Topic 1 Challenge: Persistent Console
# ==========================================
st.header("Topic 1 Challenge: Persistent Console")

if "click_count" not in st.session_state:
    st.session_state.click_count = 0

user_text = st.text_input("Enter some data:", value="Sample text", key="topic1_text")

if st.button("Submit & Increment"):
    st.session_state.click_count += 1

st.write("Current Input Value:", user_text)
st.write("Button Click Count:", st.session_state.click_count)