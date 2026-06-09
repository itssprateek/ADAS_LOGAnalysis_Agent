import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

os.makedirs("data/requirements", exist_ok=True)
os.makedirs("data/logs", exist_ok=True)
os.makedirs("data/simulation_results", exist_ok=True)

# 1. Requirements Data
requirements = [
    {
        "requirement_id": "REQ_ACC_001",
        "feature": "Adaptive Cruise Control",
        "requirement_text": "The ACC system shall maintain a safe distance from the lead vehicle and apply braking when the lead vehicle decelerates suddenly.",
        "priority": "High",
        "safety_relevance": "ASIL-B",
    },
    {
        "requirement_id": "REQ_AEB_001",
        "feature": "Automatic Emergency Braking",
        "requirement_text": "The AEB system shall detect a stationary obstacle and apply emergency braking to avoid or reduce collision impact.",
        "priority": "Critical",
        "safety_relevance": "ASIL-C",
    },
    {
        "requirement_id": "REQ_LKA_001",
        "feature": "Lane Keep Assist",
        "requirement_text": "The LKA system shall detect lane departure and apply corrective steering when the vehicle drifts from its lane.",
        "priority": "High",
        "safety_relevance": "ASIL-B",
    },
]

pd.DataFrame(requirements).to_csv(
    "data/requirements/adas_requirements.csv", index=False
)

# 2. ADAS Logs Data
np.random.seed(42)

rows = []
start_time = datetime.now()

scenarios = [
    "ACC_LEAD_BRAKE",
    "AEB_OBSTACLE",
    "LKA_LANE_DRIFT",
    "SENSOR_FAILURE",
]

for scenario in scenarios:
    for i in range(100):
        timestamp = start_time + timedelta(milliseconds=i * 100)

        ego_speed = np.random.normal(90, 5)
        lead_vehicle_distance = np.random.normal(35, 8)
        relative_speed = np.random.normal(-5, 3)
        brake_pressure = np.random.normal(20, 10)
        steering_angle = np.random.normal(0, 3)
        lane_offset = np.random.normal(0, 0.2)

        acc_status = "ON" if scenario == "ACC_LEAD_BRAKE" else "OFF"
        aeb_status = "ON" if scenario == "AEB_OBSTACLE" else "OFF"
        collision_warning = "NO"
        sensor_status = "OK"

        if scenario == "ACC_LEAD_BRAKE" and i > 50:
            lead_vehicle_distance = np.random.normal(12, 3)
            brake_pressure = np.random.normal(65, 10)
            relative_speed = np.random.normal(-18, 4)

        if scenario == "AEB_OBSTACLE" and i > 60:
            lead_vehicle_distance = np.random.normal(7, 2)
            brake_pressure = np.random.normal(90, 5)
            collision_warning = "YES"

        if scenario == "LKA_LANE_DRIFT" and i > 45:
            lane_offset = np.random.normal(0.9, 0.2)
            steering_angle = np.random.normal(-6, 2)

        if scenario == "SENSOR_FAILURE" and i > 40:
            sensor_status = "FAULT"
            lead_vehicle_distance = np.nan

        rows.append(
            {
                "timestamp": timestamp,
                "scenario_id": scenario,
                "ego_speed": round(ego_speed, 2),
                "lead_vehicle_distance": round(lead_vehicle_distance, 2)
                if not pd.isna(lead_vehicle_distance)
                else np.nan,
                "relative_speed": round(relative_speed, 2),
                "brake_pressure": round(brake_pressure, 2),
                "steering_angle": round(steering_angle, 2),
                "lane_offset": round(lane_offset, 2),
                "acc_status": acc_status,
                "aeb_status": aeb_status,
                "collision_warning": collision_warning,
                "sensor_status": sensor_status,
            }
        )

pd.DataFrame(rows).to_csv("data/logs/adas_logs.csv", index=False)

# 3. Simulation Results Data
simulation_results = [
    {
        "test_id": "TC_ACC_001",
        "scenario_id": "ACC_LEAD_BRAKE",
        "feature": "Adaptive Cruise Control",
        "test_status": "FAIL",
        "failure_reason": "Unsafe following distance detected",
        "min_distance": 8.4,
        "max_brake_pressure": 78.5,
        "lane_departure": "NO",
        "sensor_failure": "NO",
        "execution_time_sec": 12.4,
    },
    {
        "test_id": "TC_AEB_001",
        "scenario_id": "AEB_OBSTACLE",
        "feature": "Automatic Emergency Braking",
        "test_status": "PASS",
        "failure_reason": "None",
        "min_distance": 5.2,
        "max_brake_pressure": 96.1,
        "lane_departure": "NO",
        "sensor_failure": "NO",
        "execution_time_sec": 10.7,
    },
    {
        "test_id": "TC_LKA_001",
        "scenario_id": "LKA_LANE_DRIFT",
        "feature": "Lane Keep Assist",
        "test_status": "FAIL",
        "failure_reason": "Lane deviation exceeded threshold",
        "min_distance": 30.5,
        "max_brake_pressure": 18.2,
        "lane_departure": "YES",
        "sensor_failure": "NO",
        "execution_time_sec": 9.8,
    },
    {
        "test_id": "TC_SENSOR_001",
        "scenario_id": "SENSOR_FAILURE",
        "feature": "Sensor Diagnostics",
        "test_status": "FAIL",
        "failure_reason": "Radar sensor timeout",
        "min_distance": np.nan,
        "max_brake_pressure": 0,
        "lane_departure": "NO",
        "sensor_failure": "YES",
        "execution_time_sec": 8.1,
    },
]

pd.DataFrame(simulation_results).to_csv(
    "data/simulation_results/simulation_results.csv", index=False
)

print("Sample ADAS project data created successfully.")
print("Created:")
print("- data/requirements/adas_requirements.csv")
print("- data/logs/adas_logs.csv")
print("- data/simulation_results/simulation_results.csv")