import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

INPUT_PATH = "data/requirements/adas_requirements.csv"
OUTPUT_PATH = "reports/generated_test_cases.csv"


def generate_test_cases():
    df = pd.read_csv(INPUT_PATH)

    results = []

    for _, row in df.iterrows():
        prompt = f"""
You are an ADAS Test Automation Engineer.

Generate one structured test case from this requirement.

Requirement ID: {row['requirement_id']}
Feature: {row['feature']}
Requirement: {row['requirement_text']}
Priority: {row['priority']}
Safety Relevance: {row['safety_relevance']}

Return only:
Test Case ID:
Scenario:
Preconditions:
Test Steps:
Expected Result:
Edge Scenarios:
Priority:
Safety Relevance:
"""

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        results.append({
            "requirement_id": row["requirement_id"],
            "feature": row["feature"],
            "generated_test_case": response.choices[0].message.content
        })

    output_df = pd.DataFrame(results)
    output_df.to_csv(OUTPUT_PATH, index=False)

    print("Test cases generated.")
    print(output_df)


if __name__ == "__main__":
    generate_test_cases()