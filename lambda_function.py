
import json
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb')

# Select the visitor counter table
table = dynamodb.Table('VisitorCounter')

def lambda_handler(event, context):

    # Increase visitor count by 1
    response = table.update_item(
        Key={
            'id': 'visitor'
        },
        UpdateExpression='ADD #c :inc',
        ExpressionAttributeNames={
            '#c': 'count'
        },
        ExpressionAttributeValues={
            ':inc': 1
        },
        ReturnValues='UPDATED_NEW'
    )

    # Get updated visitor count
    count = int(response['Attributes']['count'])

    # Return count to website
    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET,OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Content-Type': 'application/json'
        },
        'body': json.dumps({
            'count': count
        })
    }
