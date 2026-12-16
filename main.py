import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/spaceMissions.csv")

# Basic analysis of the dataset
#print(df.head())
#print(df.tail())
#print(df.shape)
#print(df.columns)
#print(df.info())


# 1. General statistics (dashboard cards)


# The most expensive space mission details
expensive_mission = df.loc[df["Cost_Million"].idxmax()]
#print(expensive_mission)

# The average mission cost
average_cost = df["Cost_Million"].mean()
#print(average_cost)

# Total number of missions
total_missions = len(df)
#print(total_missions)

# Lowest mission cost
lowest_cost = df["Cost_Million"].min()
#print(lowest_cost)

# Total no of agencies
total_agencies = df["Agency"].nunique()
#print(total_agencies)

# Overall mission success rate
successful_rate = (df["Success"] == "Yes").sum()
success_rate = (successful_rate/total_missions)*100
#print(success_rate)


# 2. Agency analysis


# Space Agencies present in our dataset and how many missions 
# done by each agency.
agencies = df["Agency"].value_counts()
#print(agencies)
missions_per_agency = plt.bar(agencies.index,agencies.values)
plt.title("Number of Missions per Agency")
plt.xlabel("Space Agencies")
plt.ylabel("Number of Missions")
for i, value in enumerate(agencies.values):
    plt.text(i, value, str(value), ha="center", va="bottom")
plt.show()


# Agency-wise average mission cost
agency_avg_cost = df.groupby("Agency")["Cost_Million"].mean()
#print(agency_avg_cost)
avg_costOf_agency = plt.bar(agency_avg_cost.index,agency_avg_cost.values)
plt.title("Average Mission Cost per Agency")
plt.xlabel("Space Agencies")
plt.ylabel("Average Cost (Million)")
plt.show()

# Most active agency	        
most_active_agency = agencies.idxmax()
active_numberOf_missions = agencies.max()
#print("Most Active Agency:", most_active_agency)
#print("Total Missions:", active_numberOf_missions)

# The success rate per agency
agency_success_rate = (
    df["Success"].eq("Yes")         # ".eq()" is equals to method in pandas
    .groupby(df["Agency"])
    .mean() * 100
)
#print(agency_success_rate)
succes_rateOf_agency = plt.bar(agency_success_rate.index,agency_success_rate.values)
plt.title("Success Rate per Agency")
plt.xlabel("Space Agencies")
plt.ylabel("Success Rate (%)")
plt.show()


# 3. Mission analysis


# Most expensive mission of all
expensive_mission_ofAll = df["Cost_Million"].max()
expensive_mission_name = agencies.idxmax()
print("Most Expensive Mission:",expensive_mission_name,"-",expensive_mission_ofAll)

# least expensive mission of all
least_expensive_ofAll = df["Cost_Million"].min()
least_expensive_name = agencies.idxmin()
print("Least Expensive Mission:",least_expensive_name,"-",least_expensive_ofAll)
