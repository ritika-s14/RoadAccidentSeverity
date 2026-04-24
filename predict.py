import joblib
import pandas as pd

model = joblib.load("models/accident_severity_model.pkl")

# Example new accident
sample = pd.DataFrame(
    [[150,3, 3, 2, 2]],
    columns=["Speed", "Weather", "Time", "Road_Condition", "Light"]
)

prediction = model.predict(sample)
print("Predicted Accident Severity:", prediction)
