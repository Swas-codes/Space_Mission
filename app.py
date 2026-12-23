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
df["Decade"] = (df["Launch_Year"] // 10) * 10

st.markdown("""<div class="hero-banner">
<div class="hero-tag">✦ MISSION CONTROL · DATA OVERVIEW</div>
<div class="hero-title">Beyond the Known Universe.</div>
<div class="hero-description">Explore space missions, compare agencies, and uncover
    discoveries across decades.</div>
<div class="hero-line"></div></div>""", unsafe_allow_html=True)
page = st.sidebar.radio(
    "Explore",
    ["Mission Overview",
     "Agency Insights",
     "Mission Analysis",
     "Launch Timeline",
     "Mission Database"]
)
st.sidebar.title("Agency Orbit")
selected_agency = st.sidebar.selectbox(
    "Select Space Agency",
    ["All"] + list(df["Agency"].unique())
)
if selected_agency == "All":
    filtered_df = df
else:
    filtered_df = df[df["Agency"] == selected_agency]

if page == "Mission Overview":
    st.markdown("""
    <div class="section-heading">Mission Statistics at a Glance.""",unsafe_allow_html=True)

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

    left_col, right_col = st.columns(2, gap="small")
    with left_col:
      st.markdown(
        '<p class="custom-subheader">Mission Success Distribution</p>',
        unsafe_allow_html=True
      )
      success_counts = filtered_df["Success"].value_counts()
      fig, ax = plt.subplots(figsize=(3, 2.5))
      ax.pie(success_counts.values,
        labels=success_counts.index,
        autopct="%1.1f%%",
        colors=[
            "#8254E8" if x == "Yes" else "#398BFF"
            for x in success_counts.index
        ],
        startangle=90,
        textprops={
            "color": "white",
            "fontsize": 10,
            "fontweight": "bold"
        },
        wedgeprops={
            "edgecolor": "#151D38",
            "linewidth": 2
        }
    )
      fig.patch.set_facecolor("#151D38")
      ax.set_facecolor("#151D38")
      fig.tight_layout()
      st.pyplot(fig, width="stretch")
      plt.close(fig)
    
    with right_col:
      st.markdown('<p class="custom-subheader">Cosmic Inspiration</p>',
      unsafe_allow_html=True
    )
      st.markdown("""<div class="quote-card">
        <div class="quote-symbol">✦</div>
        <p class="quote-text">
            "Somewhere, something incredible is waiting to be known."
        </p>
        <div class="quote-author">— Carl Sagan</div>
        <div class="quote-footer">
            KEEP EXPLORING. KEEP DISCOVERING.
        </div>
    </div>""", unsafe_allow_html=True)

elif page == "Mission Database":
   st.markdown("""<div class="section-heading">Data insights""",unsafe_allow_html=True)
   st.caption("Explore the complete dataset containing all recorded space missions.")
   st.dataframe(df, use_container_width=True)
   st.caption("This table updates according to the selected space agency.")
   st.dataframe(filtered_df, use_container_width=True)

elif page == "Agency Insights":
    st.markdown("""
    <div class="section-heading">Agency Intelligence""",unsafe_allow_html=True)
    most_active_agency = filtered_df["Agency"].value_counts().idxmax()
    st.markdown('<p class="custom-subheader">Most Active Space Agency</p>',unsafe_allow_html=True)
    st.metric("Leading Agency", most_active_agency)

    st.markdown('<p class="custom-subheader">Missions per Space Agency</p>',unsafe_allow_html=True)
    missions_per_agency = filtered_df["Agency"].value_counts()
    st.bar_chart(missions_per_agency)

    st.markdown('<p class="custom-subheader">Average Mission Cost per Agency</p>',unsafe_allow_html=True)
    avg_cost_agency = filtered_df.groupby("Agency")["Cost_Million"].mean()
    st.bar_chart(avg_cost_agency)

    agency_success_rate = (filtered_df["Success"] == "Yes").groupby(df["Agency"]).mean() * 100
    st.markdown('<p class="custom-subheader">Success Rate per Agency</p>',unsafe_allow_html=True)
    st.bar_chart(agency_success_rate)


elif page == "Mission Analysis":
    st.markdown("""<div class="section-heading">Mission Cost Analysis""",unsafe_allow_html=True)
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
    st.markdown('<p class="custom-subheader">Successful Missions vs Unsuccessful Missions</p>',unsafe_allow_html=True)
    mission_results = filtered_df["Success"].value_counts()
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.pie(
    mission_results.values,
    labels=mission_results.index,
    autopct="%1.1f%%",
    colors=["#8254E8", "#398BFF"],
    startangle=90,
    textprops={
        "color": "white",
        "fontsize": 10,
        "fontweight": "bold"
    },
    wedgeprops={
        "edgecolor": "#151D38",
        "linewidth": 2
    }
)
    # Match metric card background
    fig.patch.set_facecolor("#151D38")
    ax.set_facecolor("#151D38")
    st.pyplot(fig,width='content')
    plt.close(fig)

    st.markdown('<p class="custom-subheader">Mission Duration Analysis</p>',unsafe_allow_html=True)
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
    st.markdown("""<div class="section-heading">Cosmic Chronology""",unsafe_allow_html=True)

    st.markdown("""<p class="custom-subheader">Missions Launched per Year</p>""",unsafe_allow_html=True)
    missions_per_year = filtered_df["Launch_Year"].value_counts().sort_index()
    st.line_chart(missions_per_year)

    st.markdown('<p class="custom-subheader">Missions Launched per Decade</p>',unsafe_allow_html=True)
    missions_per_decade = filtered_df["Decade"].value_counts().sort_index()
    st.bar_chart(missions_per_decade)

    st.markdown('<p class="custom-subheader">Average Mission Cost Over the Years</p>',unsafe_allow_html=True)
    avg_cost_per_year = filtered_df.groupby("Launch_Year")["Cost_Million"].mean()
    st.line_chart(avg_cost_per_year)

