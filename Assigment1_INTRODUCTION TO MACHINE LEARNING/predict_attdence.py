import json
import os

# Load the saved best model
model_path = os.path.join(os.path.dirname(__file__), "fest_model.json")
with open(model_path, "r") as f:
    model = json.load(f)

feature = model["feature"]
threshold = model["threshold"]
direction = model["direction"]

print(f"Loaded rule: {feature} {direction} {threshold}")

# 3 students: (hostel_distance_km, reg_days_before)
students = [
    {"hostel_distance_km": 2, "reg_days_before": 3},
    {"hostel_distance_km": 7, "reg_days_before": 10},
    {"hostel_distance_km": 12, "reg_days_before": 25},
]

for s in students:
    value = s[feature]
    if direction == "<=":
        pred = 1 if value <= threshold else 0
    else:
        pred = 1 if value >= threshold else 0

    label = "Will Attend" if pred == 1 else "Will Not Attend"
    print(f"({s['hostel_distance_km']} km, {s['reg_days_before']} days) -> {pred} ({label})")