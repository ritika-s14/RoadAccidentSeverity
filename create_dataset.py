import pandas as pd
import random

# Number of records
n = 1000

data = {
    "Speed": [random.randint(20, 120) for _ in range(n)],
    "Weather": [random.choice(["Clear", "Rainy", "Foggy"]) for _ in range(n)],
    "Time": [random.choice(["Morning", "Afternoon", "Evening", "Night"]) for _ in range(n)],
    "Road_Condition": [random.choice(["Dry", "Wet", "Damaged"]) for _ in range(n)],
    "Light": [random.choice(["Daylight", "Streetlight", "Dark"]) for _ in range(n)],
    "Severity": []
}

# Rule-based severity assignment using Speed, Weather, and Time
for i in range(n):

    speed = data["Speed"][i]
    weather = data["Weather"][i]
    time = data["Time"][i]

    # High severity conditions
    if speed > 90 and (weather in ["Rainy", "Foggy"]) and (time in ["Evening", "Night"]):
        data["Severity"].append("High")

    # Medium severity conditions
    elif speed > 60 and (weather in ["Rainy", "Foggy"] or time in ["Evening", "Night"]):
        data["Severity"].append("Medium")

    # Low severity conditions
    else:
        data["Severity"].append("Low")

# Convert to dataframe
df = pd.DataFrame(data)

# Save dataset
df.to_csv("data/accident_severity_dataset.csv", index=False)

print("Dataset created successfully with", n, "records")
