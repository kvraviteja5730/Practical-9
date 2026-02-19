import json

def lambda_handler(event, context):
    print("Lambda 1 received:", event)
    
    result = {
        "message": "Hello from Lambda 1",
        "value": event.get("value", 0) + 10
    }
    
    return result
