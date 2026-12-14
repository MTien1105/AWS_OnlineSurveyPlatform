import base64
import json
import os
import uuid
from datetime import datetime, timezone
from decimal import Decimal

import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
SURVEYS_TABLE = os.environ.get("SURVEYS_TABLE", "Surveys")
table = dynamodb.Table(SURVEYS_TABLE)

ALLOWED_TYPES = {"single_choice", "multiple_choice", "rating", "text"}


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


def _parse_body(event):
    raw = event.get("body")
    if raw is None:
        return event if isinstance(event, dict) and "title" in event else {}
    if isinstance(raw, dict):
        return raw
    if event.get("isBase64Encoded"):
        raw = base64.b64decode(raw).decode("utf-8")
    return json.loads(raw)


def lambda_handler(event, context):
    try:
        data = _parse_body(event)
    except (ValueError, TypeError):
        return _response(400, {"message": "JSON body không hợp lệ"})

    title = (data.get("title") or "").strip()
    questions = data.get("questions")

    if not title:
        return _response(400, {"message": "Thiếu tiêu đề khảo sát (title)"})
    if not isinstance(questions, list) or len(questions) == 0:
        return _response(400, {"message": "Danh sách câu hỏi (questions) phải có ít nhất 1 câu"})

    for idx, q in enumerate(questions):
        if not isinstance(q, dict) or not q.get("questionId") or not q.get("text"):
            return _response(400, {"message": f"Câu hỏi thứ {idx + 1} thiếu questionId hoặc text"})
        q_type = q.get("type")
        if q_type not in ALLOWED_TYPES:
            return _response(400, {"message": f"Loại câu hỏi '{q_type}' không hợp lệ"})
        if q_type in ("single_choice", "multiple_choice"):
            opts = q.get("options")
            if not isinstance(opts, list) or len(opts) < 2:
                return _response(
                    400,
                    {"message": f"Câu '{q['questionId']}' cần ít nhất 2 lựa chọn (options)"},
                )

    survey_id = (data.get("surveyId") or "").strip() or f"sv-{uuid.uuid4().hex[:8]}"
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    item = {
        "surveyId": survey_id,
        "title": title,
        "description": (data.get("description") or "").strip(),
        "questions": questions,
        "createdAt": now_iso,
    }

    try:
        table.put_item(
            Item=item,
            ConditionExpression="attribute_not_exists(surveyId)",
        )
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return _response(409, {"message": f"Khảo sát '{survey_id}' đã tồn tại"})
        return _response(500, {"message": "Lỗi lưu DynamoDB", "detail": str(exc)})

    return _response(201, {"message": "Tạo khảo sát thành công", "survey": item})
