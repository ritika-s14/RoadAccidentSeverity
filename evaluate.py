import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, classification_report

# Load test data
df = pd.read_csv("data/accident_severity_clean.csv")

X = df.drop("Severity", axis=1)
y = df["Severity"]

model = joblib.load("models/accident_severity_model.pkl")

y_pred = model.predict(X)

print("Accuracy:", accuracy_score(y, y_pred))
print("\nClassification Report:\n", classification_report(y, y_pred))
