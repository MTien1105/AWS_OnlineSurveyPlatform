import json
import os
from decimal import Decimal

import boto3

dynamodb = boto3.resource("dynamodb")
s3 = boto3.client("s3")

TABLE_NAME = os.environ.get("RESPONSES_TABLE", "SurveyResponses")
BUCKET_NAME = os.environ.get("RAW_BUCKET", "survey-raw-data-team5060")
S3_KEY = os.environ.get("EXPORT_S3_KEY", "responses/dynamo-export.json")


def convert_decimal(obj):
    if isinstance(obj, list):
        return [convert_decimal(i) for i in obj]
    if isinstance(obj, dict):
        return {k: convert_decimal(v) for k, v in obj.items()}
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    return obj


def lambda_handler(event, context):
    table = dynamodb.Table(TABLE_NAME)
    items = []

    response = table.scan()
    items.extend(response.get("Items", []))

    while "LastEvaluatedKey" in response:
        response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
        items.extend(response.get("Items", []))

    # Xuất ra định dạng JSON Lines để Glue và Athena đọc trực tiếp
    lines = [json.dumps(convert_decimal(item), ensure_ascii=False) for item in items]
    body = "\n".join(lines)

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=S3_KEY,
        Body=body.encode("utf-8"),
        ContentType="application/json",
    )

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "Exported DynamoDB responses to S3 successfully",
                "exported_count": len(items),
                "s3_path": f"s3://{BUCKET_NAME}/{S3_KEY}",
            }
        ),
    }
