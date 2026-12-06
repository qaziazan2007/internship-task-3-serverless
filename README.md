# Task 3 – Event-Driven Serverless Compute Application

## Project Overview
This project demonstrates a Python-based simulation of an event-driven serverless log-processing application.

It simulates an Amazon S3 file-upload event and passes the event information to a Lambda-style handler. The handler processes the log file and records execution details.

## Objectives
- Simulate an S3 file-upload event.
- Process text log files using Python.
- Identify and count ERROR messages.
- Generate execution records.
- Demonstrate an event-driven processing workflow.

## Technologies Used
- Python
- Visual Studio Code
- Git and GitHub
- Python File Handling
- JSON

## Project Structure
- `lambda_function.py` – Log-processing handler.
- `event_simulator.py` – Simulates an S3 upload event.
- `sample_logs.txt` – Sample application logs.
- `execution_logs.txt` – Stores execution records.

## Processing Results
The application successfully processed the sample log file.

| Metric | Result |
|---|---:|
| Total Lines | 6 |
| Total Words | 18 |
| ERROR Messages | 2 |

## Execution Logging
The application records:
- Execution timestamp
- Processed filename
- Processing results

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Run `python event_simulator.py`.
4. Check the terminal output.
5. Open `execution_logs.txt` to view execution records.

## Implementation Scope and Limitations
This project is a local simulation of an S3-triggered Lambda workflow. It does not include a live AWS deployment, actual S3 event notifications, AWS Lambda execution, or CloudWatch dashboards.

The project demonstrates the event-processing logic and local execution logging using Python.

## Conclusion
This project demonstrates the fundamental concepts of event-driven processing, serverless function logic, log analysis, and execution monitoring through a local Python implementation.