import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.set_page_config(
    page_title="Space Mission Explorer",
    page_icon="🚀",
    layout="wide"
)

df = pd.read_csv("data/spaceMissions.csv")

st.write("Explore space missions, compare agencies,"
         "and discover trends across decades.")
page = st.sidebar.radio(
    "Navigate",
    ["Mission Overview",
     "Agency Insights",
     "Mission Analysis",
     "Launch Timeline",
     "Mission Database"]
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

if page == "Mission Overview":
    st.markdown("### Mission Statistics at a Glance.")

    col1, col2, col3, col4= st.columns(4)
    st.caption("A quick summary of the selected Space Agency's Missions.")
    col1.metric("Total Missions", len(filtered_df),border=True)
    col2.metric("Total Agencies", filtered_df["Agency"].nunique(),border=True)
    col3.metric(
        "Average Cost (Million)",
        round(filtered_df["Cost_Million"].mean(), 2),
        border= True
    )
    success_rate = (filtered_df["Success"] == "Yes").mean()*100
    col4.metric("Success Rate",
                f"{success_rate:.1f}%",
                border=True)
    st.divider()
    left_col, right_col = st.columns([1, 1])
    with left_col:
     st.subheader("Mission Success Distribution")
     success_counts = filtered_df["Success"].value_counts()
     fig, ax = plt.subplots(figsize=(3, 3))
     ax.pie(
        success_counts,
        labels=success_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#8254E8", "#398BFF"],
        wedgeprops={"width": 0.36, "edgecolor": "#080D20"},
        textprops={"color": "white"}
    )
    fig.patch.set_facecolor("#080D20")
    ax.set_facecolor("#080D20")

    st.pyplot(fig,use_container_width=False)
    plt.close(fig)
    
elif page == "Mission Database":
   st.caption("Explore the complete dataset containing all recorded space missions.")
   st.dataframe(df, use_container_width=True)
   st.caption("This table updates according to the selected space agency.")
   st.dataframe(filtered_df, use_container_width=True)

elif page == "Agency Insights":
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

