
from pathlib import Path
from datetime import datetime


def process_logs(text):
    lines = text.splitlines()

    total_lines = len(lines)
    total_words = len(text.split())

    error_count = sum(
        1 for line in lines if "ERROR" in line.upper()
    )

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "error_count": error_count
    }


def lambda_handler(event, context):
    print("Log processing function started")
    print("Event received:", event)

    file_name = event["Records"][0]["s3"]["object"]["key"]

    file_path = Path(__file__).parent / file_name

    with open(file_path, "r") as file:
        sample_text = file.read()

    results = process_logs(sample_text)

    print("Log processing completed successfully")
    print("Execution summary:", results)

    # Save execution records
    log_path = Path(__file__).parent / "execution_logs.txt"

    with open(log_path, "a") as log_file:
        log_file.write(f"Execution Time: {datetime.now()}\n")
        log_file.write(f"File Processed: {file_name}\n")
        log_file.write(f"Results: {results}\n")
        log_file.write("-" * 40 + "\n")

    return results


