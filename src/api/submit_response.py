import base64
import json
import os
import re
import uuid
from datetime import datetime, timezone
from decimal import Decimal

import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
SURVEYS_TABLE = os.environ.get("SURVEYS_TABLE", "Surveys")
RESPONSES_TABLE = os.environ.get("RESPONSES_TABLE", "SurveyResponses")
ID_PATTERN = re.compile(r"^[a-zA-Z0-9_.@-]{1,64}$")

surveys_table = dynamodb.Table(SURVEYS_TABLE)
responses_table = dynamodb.Table(RESPONSES_TABLE)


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
        return event if isinstance(event, dict) and "answers" in event else {}
    if isinstance(raw, dict):
        return raw
    if event.get("isBase64Encoded"):
        raw = base64.b64decode(raw).decode("utf-8")
    return json.loads(raw)


def lambda_handler(event, context):
    path_params = event.get("pathParameters") or {}
    survey_id = (path_params.get("id") or event.get("surveyId") or "").strip()
    if not survey_id:
        return _response(400, {"message": "Thiếu surveyId trên đường dẫn"})

    try:
        data = _parse_body(event)
    except (ValueError, TypeError):
        return _response(400, {"message": "JSON body không hợp lệ"})

    if not isinstance(data, dict):
        return _response(400, {"message": "Body phải là JSON object"})

    raw_rid = data.get("respondentId")
    respondent_id = raw_rid.strip() if isinstance(raw_rid, str) else ""
    answers = data.get("answers")

    if not respondent_id or not ID_PATTERN.match(respondent_id):
        return _response(400, {"message": "respondentId không hợp lệ (1-64 ký tự, không chứa khoảng trắng)"})
    if not isinstance(answers, dict) or len(answers) == 0:
        return _response(400, {"message": "Thiếu câu trả lời (answers phải là object {questionId: answer})"})

    # Kiểm tra khảo sát tồn tại và các câu bắt buộc đã được trả lời
    try:
        survey_res = surveys_table.get_item(Key={"surveyId": survey_id})
    except ClientError as exc:
        return _response(500, {"message": "Lỗi đọc bảng Surveys", "detail": str(exc)})

    survey = survey_res.get("Item")
    if not survey:
        return _response(404, {"message": f"Không tìm thấy khảo sát '{survey_id}'"})

    for q in survey.get("questions", []):
        qid = q.get("questionId")
        if q.get("required", True):
            val = answers.get(qid)
            if val is None or (isinstance(val, str) and not val.strip()) or (isinstance(val, list) and len(val) == 0):
                return _response(400, {"message": f"Câu hỏi '{qid}' là bắt buộc"})

    response_id = f"r-{uuid.uuid4().hex[:8]}"
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Sort key trên bảng SurveyResponses là respondentKey
    item = {
        "surveyId": survey_id,
        "respondentKey": respondent_id,
        "respondentId": respondent_id,
        "responseId": response_id,
        "answers": answers,
        "submittedAt": now_iso,
    }

    try:
        responses_table.put_item(
            Item=item,
            ConditionExpression="attribute_not_exists(surveyId) AND attribute_not_exists(respondentKey)",
        )
    except ClientError as exc:
        if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return _response(
                409,
                {
                    "message": "Bạn đã nộp khảo sát này rồi (chống nộp trùng)",
                    "surveyId": survey_id,
                    "respondentId": respondent_id,
                },
            )
        return _response(500, {"message": "Lỗi lưu DynamoDB", "detail": str(exc)})

    return _response(
        201,
        {
            "message": "Nộp khảo sát thành công",
            "surveyId": survey_id,
            "responseId": response_id,
            "respondentId": respondent_id,
            "submittedAt": now_iso,
        },
    )
