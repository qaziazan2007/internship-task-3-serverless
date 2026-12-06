
import json
from lambda_function import lambda_handler


# Simulate an S3 file-upload event
event = {
    "Records": [
        {
            "eventSource": "aws:s3",
            "eventName": "ObjectCreated:Put",
            "s3": {
                "bucket": {
                    "name": "internship-task-3-bucket"
                },
                "object": {
                    "key": "sample_logs.txt"
                }
            }
        }
    ]
}

print("Simulated file upload event:")
print(json.dumps(event, indent=4))

# Trigger the Lambda handler
lambda_handler(event, None)

