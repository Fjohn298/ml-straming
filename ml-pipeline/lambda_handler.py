# lambda_handler.py
import json
import boto3

def lambda_handler(event, context):
    text = event['text']
    # Cargar modelo desde S3
    prediction = "positivo"  # Simulación
    return {
        'statusCode': 200,
        'body': json.dumps({'sentiment': prediction})
    }