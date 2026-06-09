import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

INPUT_PATH = "reports/log_analysis_report.csv"
OUTPUT_PATH = "reports/triage_summary.csv"


def triage_failures():
    df = pd.read_csv(INPUT_PATH)

    summaries = []

    for _, row in df.iterrows():
        prompt = f"""
You are an ADAS test automation engineer.

Analyze this ADAS test result and create a concise failure triage summary.

Scenario ID: {row['scenario_id']}
Status: {row['status']}
Failure Reason: {row['failure_reason']}
Minimum Distance: {row['min_distance']}
Max Brake Pressure: {row['max_brake_pressure']}
Max Lane Offset: {row['max_lane_offset']}
Sensor Fault Count: {row['sensor_fault_count']}
Collision Warning Count: {row['collision_warning_count']}

Return only:
1. Root Cause
2. Severity
3. Suggested Retest
4. Tester Summary
"""

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        summaries.append({
            "scenario_id": row["scenario_id"],
            "status": row["status"],
            "failure_reason": row["failure_reason"],
            "triage_summary": response.choices[0].message.content
        })

    output_df = pd.DataFrame(summaries)
    output_df.to_csv(OUTPUT_PATH, index=False)

    print("Failure triage completed.")
    print(output_df)


if __name__ == "__main__":
    triage_failures()