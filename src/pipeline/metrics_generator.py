import pandas as pd
import os

INPUT_PATH = "reports/log_analysis_report.csv"
OUTPUT_PATH = "reports/dashboard_metrics.csv"

os.makedirs("reports", exist_ok=True)


def generate_metrics():
    df = pd.read_csv(INPUT_PATH)

    total_tests = len(df)
    passed_tests = (df["status"] == "PASS").sum()
    failed_tests = (df["status"] == "FAIL").sum()

    pass_rate = round((passed_tests / total_tests) * 100, 2)
    fail_rate = round((failed_tests / total_tests) * 100, 2)

    sensor_failures = df["failure_reason"].str.contains("Sensor", case=False).sum()
    distance_failures = df["failure_reason"].str.contains("distance", case=False).sum()
    lane_failures = df["failure_reason"].str.contains("Lane", case=False).sum()

    metrics = {
        "total_tests": total_tests,
        "passed_tests": passed_tests,
        "failed_tests": failed_tests,
        "pass_rate": pass_rate,
        "fail_rate": fail_rate,
        "sensor_failures": sensor_failures,
        "distance_failures": distance_failures,
        "lane_failures": lane_failures,
    }

    metrics_df = pd.DataFrame([metrics])
    metrics_df.to_csv(OUTPUT_PATH, index=False)

    print("Dashboard metrics generated.")
    print(metrics_df)


if __name__ == "__main__":
    generate_metrics()