import streamlit as st
st.title('Hello Streamlit')
import pandas as pd
import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

name = st.text_input("Your name:")
if st.button("Scan Now"):
    st.write("Scanning...")

slider_val = st.slider("Select a value", min_value=0, max_value=100, value=50)
st.write("Current slider value:", slider_val)

data = [
    {"name": "Web-01", "type": "web", "cpu_load": 45, "open_issues": 0},
    {"name": "DB-Main", "type": "database", "cpu_load": 88, "open_issues": 3},
    {"name": "Cache-01", "type": "cache", "cpu_load": 22, "open_issues": 0},
    {"name": "Auth-02", "type": "web", "cpu_load": 61, "open_issues": 1},
]
df = pd.DataFrame(data)
st.dataframe(df)