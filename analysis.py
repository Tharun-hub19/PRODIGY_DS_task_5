import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# Load dataset 
df = pd.read_csv("US_Accidents_March23.csv", nrows=100000)

# Select required columns
df = df[['Start_Time', 'Weather_Condition', 'Start_Lat', 'Start_Lng']]

# Drop missing values
df.dropna(inplace=True)

# Convert time and extract hour
df['Start_Time'] = pd.to_datetime(df['Start_Time'])
df['Hour'] = df['Start_Time'].dt.hour

# ANALYSIS
print("Top Weather Conditions:")
print(df['Weather_Condition'].value_counts().head(10))

print("\nAccidents by Hour:")
print(df['Hour'].value_counts().sort_index())

#  VISUALIZATION

# Accidents by Hour
plt.figure(figsize=(10,5))
sns.histplot(df['Hour'], bins=24)
plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.show()

# Weather Conditions
plt.figure(figsize=(10,5))
sns.countplot(
    y='Weather_Condition',
    data=df,
    order=df['Weather_Condition'].value_counts().iloc[:10].index
)
plt.title("Top 10 Weather Conditions")
plt.show()

# HOTSPOT MAP
sample_df = df.sample(n=1000)

m = folium.Map(
    location=[sample_df['Start_Lat'].mean(), sample_df['Start_Lng'].mean()],
    zoom_start=5
)

for _, row in sample_df.iterrows():
    folium.CircleMarker(
        location=[row['Start_Lat'], row['Start_Lng']],
        radius=2
    ).add_to(m)

m.save("hotspots.html")

print("\nMap saved as hotspots.html")

plt.figure(figsize=(10,5))
sns.histplot(df['Hour'], bins=24)

plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")

# Save image
plt.savefig("accidents_by_hour.png")

plt.show()

plt.figure(figsize=(10,5))
sns.countplot(
    y='Weather_Condition',
    data=df,
    order=df['Weather_Condition'].value_counts().iloc[:10].index
)

plt.title("Top 10 Weather Conditions")

# Save image
plt.savefig("weather_conditions.png")

plt.show()