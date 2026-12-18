import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Space Mission Explorer",
    page_icon="🚀",
    layout="wide"
)

df = pd.read_csv("data/spaceMissions.csv")

st.write("Welcome to my Space Mission Dashboard!")
page = st.sidebar.radio(
    "Navigate",
    ["Overview", "Agency Analysis", "Mission Analysis",
     "Time Analysis", "Dataset"]
)
st.sidebar.title("Filters")
selected_agency = st.sidebar.selectbox(
    "Select Space Agency",
    ["All"] + list(df["Agency"].unique())
)
if selected_agency == "All":
    filtered_df = df
else:
    filtered_df = df[df["Agency"] == selected_agency]

if page == "Overview":
    st.markdown("### Mission Statistics")
    st.subheader("Overview")

    col1, col2, col3 = st.columns(3)
    st.caption("A quick summary of the selected Space Agency's Missions.")
    col1.metric("Total Missions", len(filtered_df))
    col2.metric("Total Agencies", filtered_df["Agency"].nunique())
    col3.metric(
        "Average Cost (Million)",
        round(filtered_df["Cost_Million"].mean(), 2)
    )

elif page == "Dataset":
   st.caption("Explore the complete dataset containing all recorded space missions.")
   st.dataframe(df, use_container_width=True)
   st.caption("This table updates according to the selected space agency.")
   st.dataframe(filtered_df, use_container_width=True)

elif page == "Agency Analysis":
    st.markdown("### Agency Intelligence")
    most_active_agency = filtered_df["Agency"].value_counts().idxmax()
    st.subheader("Most Active Space Agency")
    st.metric("Leading Agency", most_active_agency)
    
    st.subheader("Missions per Space Agency")
    missions_per_agency = filtered_df["Agency"].value_counts()
    st.bar_chart(missions_per_agency)

    st.subheader("Average Mission Cost per Agency")
    avg_cost_agency = filtered_df.groupby("Agency")["Cost_Million"].mean()
    st.bar_chart(avg_cost_agency)

    agency_success_rate = (filtered_df["Success"] == "Yes").groupby(df["Agency"]).mean() * 100
    st.subheader("Success Rate per Agency")
    st.bar_chart(agency_success_rate)


elif page == "Mission Analysis":
    st.subheader("Mission Analysis")
    st.markdown("### Mission Cost Analysis")
    most_expensive = filtered_df.loc[
    filtered_df["Cost_Million"].idxmax()
]
    least_expensive = filtered_df.loc[
    filtered_df["Cost_Million"].idxmin()
]
    col1, col2 = st.columns(2)
    col1.metric("Most Expensive Mission", most_expensive["Mission"])
    col2.metric("Least Expensive Mission", least_expensive["Mission"])
    
    # Since Streamlit's built-in st.bar_chart() creates a bar chart,
    #  we'll use Matplotlib for this one.
    st.subheader("Successful Missions vs Unsuccessful Missions")
    mission_results = filtered_df["Success"].value_counts()
    plt.pie(mission_results.values,
        labels=mission_results.index,
        autopct="%1.1f%%")
    st.pyplot(plt)
    plt.close()

    st.subheader("Mission Duration Analysis")
    avg_duration = filtered_df["Duration_Days"].mean()
    longest_mission = filtered_df.loc[filtered_df["Duration_Days"].idxmax()]
    shortest_mission = filtered_df.loc[filtered_df["Duration_Days"].idxmin()]

    col1, col2, col3 = st.columns(3)
    col1.metric("Average Duration (Days)", round(avg_duration, 2))
    col2.metric("Longest Mission", longest_mission["Mission"])
    col3.metric("Shortest Mission", shortest_mission["Mission"])

    st.write("Longest Mission Duration:", longest_mission["Duration_Days"], "days")
    st.write("Shortest Mission Duration:", shortest_mission["Duration_Days"], "days")

else:
    st.subheader("Time Analysis")
    st.markdown("### Missions Launched per Year")
    missions_per_year = filtered_df["Launch_Year"].value_counts().sort_index()
    st.line_chart(missions_per_year)
    
    st.markdown("### Missions Launched per Decade")    
    df["Decade"] = (df["Launch_Year"] // 10) * 10
    missions_per_decade = filtered_df["Decade"].value_counts().sort_index()
    st.bar_chart(missions_per_decade)

    st.markdown("### Average Mission Cost Over the Years")
    avg_cost_per_year = filtered_df.groupby("Launch_Year")["Cost_Million"].mean()
    st.line_chart(avg_cost_per_year)

