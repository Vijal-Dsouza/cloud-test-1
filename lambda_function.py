import json
import boto3
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

table_name = "Emp_Master"
dynamo = boto3.resource('dynamodb').Table(table_name)

def lambda_handler(event, context):

    method = event["httpMethod"]
    if method == "POST":
        body = json.loads(event['body'])
        result = dynamo.put_item(Item=body)
        logger.info("Put item %s", result)
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Item created"})
        }

    
    elif method == "GET":
        emp_id = event["queryStringParameters"]["Emp_Id"]
        result = dynamo.get_item(
            Key={'Emp_Id': emp_id}
        )
        logger.info("Scan items %s", result)
        return{
            "statusCode": 200,
            "body": json.dumps(result["Item"])
        }
    else:
        message = "invalid method"
        return {
            "statusCode": 400,
            "body": json.dumps({"error": message})
        }
