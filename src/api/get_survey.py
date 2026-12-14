import json
import os
from decimal import Decimal

import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
SURVEYS_TABLE = os.environ.get("SURVEYS_TABLE", "Surveys")
table = dynamodb.Table(SURVEYS_TABLE)


def _response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json; charset=utf-8",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type,Authorization",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
        },
        "body": json.dumps(body, ensure_ascii=False, default=_json_default),
    }


def _json_default(obj):
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    raise TypeError


def lambda_handler(event, context):
    path_params = event.get("pathParameters") or {}
    survey_id = (path_params.get("id") or event.get("surveyId") or "").strip()

    if not survey_id:
        return _response(400, {"message": "Thiếu tham số surveyId trên đường dẫn"})

    try:
        res = table.get_item(Key={"surveyId": survey_id})
    except ClientError as exc:
        return _response(500, {"message": "Lỗi đọc DynamoDB", "detail": str(exc)})

    item = res.get("Item")
    if not item:
        return _response(404, {"message": f"Không tìm thấy khảo sát '{survey_id}'"})

    return _response(200, item)
