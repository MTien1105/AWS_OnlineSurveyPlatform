import json
import os
from collections import Counter

import boto3

s3 = boto3.client("s3")

BUCKET_NAME = os.environ.get("RAW_BUCKET", os.environ.get("BUCKET_NAME", "survey-raw-data-team5060"))
S3_KEY = os.environ.get("S3_KEY", "responses/dynamo-export.json")


def lambda_handler(event, context):
    obj = s3.get_object(Bucket=BUCKET_NAME, Key=S3_KEY)
    raw = obj["Body"].read().decode("utf-8").strip()

    counts = Counter()
    total = 0

    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        item = json.loads(line)
        total += 1

        # Đọc đúng định dạng answers ({questionId: answer}) từ DynamoDB SurveyResponses
        answers = item.get("answers")
        if isinstance(answers, dict):
            for val in answers.values():
                if isinstance(val, list):
                    for v in val:
                        counts[str(v)] += 1
                elif val is not None and str(val).strip():
                    counts[str(val)] += 1
        elif "answer" in item:
            counts[str(item["answer"])] += 1

    results = []
    for ans, cnt in counts.most_common():
        pct = round((cnt * 100.0 / total), 2) if total > 0 else 0
        results.append({
            "answer": ans,
            "total_votes": cnt,
            "percentage": pct,
        })

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json; charset=utf-8",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type,Authorization",
        },
        "body": json.dumps(
            {
                "total_responses": total,
                "results": results,
            },
            ensure_ascii=False,
        ),
    }
