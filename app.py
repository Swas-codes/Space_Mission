import streamlit as st
import pandas as pd

df = pd.read_csv("data/spaceMissions.csv")

st.title("Space Mission Data Explorer")
st.write("Welcome to my Space Mission Dashboard!")
st.subheader("Space Mission Dataset")

st.metric("Total Space Missions", len(df))       #the total number of missions above the dataset.
col1, col2, col3 = st.columns(3)
col1.metric("Total Missions", len(df))
col2.metric("Total Agencies", df["Agency"].nunique())
col3.metric("Average Cost (Million)", round(df["Cost_Million"].mean(), 2))
st.dataframe(df)
