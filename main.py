import numpy as np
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

# Total no of agencies          # Example Output: NASA ISRO USSR (Returns only the names)
total_agencies = df["Agency"].nunique()
#print(total_agencies)

# Overall mission success rate
successful_rate = (df["Success"] == "Yes").sum()
success_rate = (successful_rate/total_missions)*100
#print(success_rate)


# 2. Agency analysis


# Space Agencies present in our dataset and how many missions 
# done by each agency.
agencies = df["Agency"].value_counts()        # example : NASA 33, ISRO 24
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

# Calculate Successful vs Unsuccessful missions.
mission_results = df["Success"].value_counts()
colors = ["blue","red"]
#print(mission_results)
plt.pie(mission_results.values,
        labels=mission_results.index,
        autopct="%1.1f%%",
        colors=colors)
plt.title("Mission Success Distribution")
plt.show()

# The Average Duration of Missions
avg_days = df["Duration_Days"].mean()
#print(avg_days)
longest_duration = df.loc[df["Duration_Days"].idxmax()]
print(longest_duration["Mission"])
print(longest_duration["Duration_Days"])

shortest_duration = df.loc[df["Duration_Days"].idxmin()]
print(shortest_duration["Mission"])
print(shortest_duration["Duration_Days"])

agency_avg_duration = df.groupby("Agency")["Duration_Days"].mean()
#print(agency_avg_duration)
plt.bar(agency_avg_duration.index,agency_avg_duration.values)
plt.title("Average Mission Duration per Agency")
plt.xlabel("Agencies")
plt.ylabel("Average Duration Days")
plt.show()


# 4. Time-based analysis


# Missions launched per year
launched_missions = df["Launch_Year"].value_counts().sort_index()
plt.plot(launched_missions.index,launched_missions.values, marker="o")
plt.title("Missions Launched per Year")
plt.xlabel("Launch Year")
plt.ylabel("Number of Missions")
plt.show()

# Missions launched per decade
df["Decade"] = (df["Launch_Year"] // 10) * 10
missions_per_decade = df["Decade"].value_counts().sort_index()
#print(missions_per_decade)
plt.bar(missions_per_decade.index,missions_per_decade.values,width=6)
plt.title("Missions launched per decade")
plt.xlabel("Decade")
plt.ylabel("Number of Missions")
plt.show()

# Average cost over the years
avg_cost_per_year = df.groupby("Launch_Year")["Cost_Million"].mean()
#print(avg_cost_per_year)
plt.plot(avg_cost_per_year.index,avg_cost_per_year.values,marker="o")
plt.title("Average cost over the years")
plt.xlabel("Years")
plt.ylabel("Average Cost")
plt.show()


# 5. Numerical analysis (NumPy)


# Mean mission cost
mean_cost = np.mean(df["Cost_Million"])
#print(mean_cost)

# Median mission cost
median_cost = np.median(df["Cost_Million"])
#print(median_cost)

# Standard deviation cost - It measures how spread out the mission costs are from their average.
std_cost = np.std(df["Cost_Million"])
#print(std_cost)

# Cost range - It calculates the difference between the highest and lowest costs.
cost_range = np.ptp(df["Cost_Million"])  
#print(cost_range)

# Identify above-average costs — Boolean filtering
above_average = df[df["Cost_Million"] > mean_cost]
#print(above_average)