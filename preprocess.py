import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/accident_severity_dataset.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset info:")
print(df.info())

# Encode categorical columns
le = LabelEncoder()
for col in ["Weather", "Time", "Road_Condition", "Light", "Severity"]:
    df[col] = le.fit_transform(df[col])

# Save processed data
df.to_csv("data/accident_severity_clean.csv", index=False)

print("\nPreprocessing completed and saved.")
