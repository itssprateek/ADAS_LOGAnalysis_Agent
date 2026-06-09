import pandas as pd
import os

LOG_PATH = "data/logs/adas_logs.csv"
REPORT_PATH = "reports/log_analysis_report.csv"

os.makedirs("reports", exist_ok=True)


def analyze_logs():
    df = pd.read_csv(LOG_PATH)

    results = []

    for scenario_id, group in df.groupby("scenario_id"):
        min_distance = group["lead_vehicle_distance"].min()
        max_brake_pressure = group["brake_pressure"].max()
        max_lane_offset = group["lane_offset"].abs().max()
        sensor_fault_count = (group["sensor_status"] == "FAULT").sum()
        collision_warning_count = (group["collision_warning"] == "YES").sum()

        status = "PASS"
        failure_reason = "None"

        if sensor_fault_count > 0:
            status = "FAIL"
            failure_reason = "Sensor fault detected"

        elif min_distance < 10:
            status = "FAIL"
            failure_reason = "Unsafe following distance"

        elif max_lane_offset > 0.7:
            status = "FAIL"
            failure_reason = "Lane deviation exceeded threshold"

        results.append({
            "scenario_id": scenario_id,
            "status": status,
            "failure_reason": failure_reason,
            "min_distance": round(min_distance, 2) if pd.notna(min_distance) else None,
            "max_brake_pressure": round(max_brake_pressure, 2),
            "max_lane_offset": round(max_lane_offset, 2),
            "sensor_fault_count": int(sensor_fault_count),
            "collision_warning_count": int(collision_warning_count),
        })

    report_df = pd.DataFrame(results)
    report_df.to_csv(REPORT_PATH, index=False)

    print("Log analysis completed.")
    print(report_df)


if __name__ == "__main__":
    analyze_logs()