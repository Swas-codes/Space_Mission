import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/spaceMissions.csv")

st.title("Space Mission Data Explorer")
st.write("Welcome to my Space Mission Dashboard!")
st.subheader("Space Mission Dataset")

col1, col2, col3 = st.columns(3)
col1.metric("Total Missions", len(df))
col2.metric("Total Agencies", df["Agency"].nunique())
col3.metric("Average Cost (Million)", round(df["Cost_Million"].mean(), 2))
st.dataframe(df)

st.subheader("Missions per Space Agency")
missions_per_agency = df["Agency"].value_counts()
st.bar_chart(missions_per_agency)

st.subheader("Average Mission Cost per Agency")
avg_cost_agency = df.groupby("Agency")["Cost_Million"].mean()
st.bar_chart(avg_cost_agency)

most_active_agency = df["Agency"].value_counts().idxmax()
st.subheader("Most Active Space Agency")
st.metric("Leading Agency", most_active_agency)

agency_success_rate = (df["Success"] == "Yes").groupby(df["Agency"]).mean() * 100
st.subheader("Success Rate per Agency")
st.bar_chart(agency_success_rate)

# Since Streamlit's built-in st.bar_chart() creates a bar chart,
#  we'll use Matplotlib for this one.
st.subheader("Successful Missions vs Unsuccessful Missions")
mission_results = df["Success"].value_counts()
plt.pie(mission_results.values,
        labels=mission_results.index,
        autopct="%1.1f%%")
st.pyplot(plt)
plt.close()


st.subheader("Mission Duration Analysis")
avg_duration = df["Duration_Days"].mean()
longest_mission = df.loc[df["Duration_Days"].idxmax()]
shortest_mission = df.loc[df["Duration_Days"].idxmin()]

col1, col2, col3 = st.columns(3)

col1.metric("Average Duration (Days)", round(avg_duration, 2))
col2.metric("Longest Mission", longest_mission["Mission"])
col3.metric("Shortest Mission", shortest_mission["Mission"])

st.write("Longest Mission Duration:", longest_mission["Duration_Days"], "days")
st.write("Shortest Mission Duration:", shortest_mission["Duration_Days"], "days")


st.subheader("Missions Launched per Year")
missions_per_year = df["Launch_Year"].value_counts().sort_index()
st.line_chart(missions_per_year)

st.subheader("Missions Launched per Decade")
df["Decade"] = (df["Launch_Year"] // 10) * 10
missions_per_decade = df["Decade"].value_counts().sort_index()
st.bar_chart(missions_per_decade)

st.subheader("Average Mission Cost Over the Years")
avg_cost_per_year = df.groupby("Launch_Year")["Cost_Million"].mean()
st.line_chart(avg_cost_per_year)

st.sidebar.title("Filters")
selected_agency = st.sidebar.selectbox(
    "Select Space Agency",
    ["All"] + list(df["Agency"].unique())
)
if selected_agency == "All":
    filtered_df = df
else:
    filtered_df = df[df["Agency"] == selected_agency]

st.subheader("Filtered Mission Dataset")
st.dataframe(filtered_df)