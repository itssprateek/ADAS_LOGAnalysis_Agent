from pipeline.log_analyzer import analyze_logs
from pipeline.metrics_generator import generate_metrics
from agents.test_case_agent import generate_test_cases
from agents.triage_agent import triage_failures


def run_pipeline():
    print("1. Analyzing ADAS logs...")
    analyze_logs()

    print("2. Generating dashboard metrics...")
    generate_metrics()

    print("3. Generating AI test cases...")
    generate_test_cases()

    print("4. Running AI failure triage...")
    triage_failures()

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()