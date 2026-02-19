import json

def lambda_handler(event, context):
    print("Lambda 2 received:", event)
    
    final_result = {
        "final_message": "Processed by Lambda 2",
        "final_value": event["value"] * 2
    }
    
    return final_result
