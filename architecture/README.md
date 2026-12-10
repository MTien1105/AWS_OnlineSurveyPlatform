# Architecture v1

| File | Mô tả |
| :--- | :--- |
| [`architecture-v1.drawio`](architecture-v1.drawio) | File nguồn sơ đồ (mở bằng https://app.diagrams.net hoặc draw.io Desktop, dùng bộ icon AWS 2024) |
| `architecture-v1.png` | Ảnh xuất từ draw.io (*File → Export as → PNG*, Zoom 200%, Border 10) |

## Sơ đồ tóm tắt (Mermaid – GitHub tự render)

```mermaid
flowchart LR
    U["Người tạo / Người trả lời"] --> FE["Web Frontend<br/>Survey Builder + Charts"]
    FE -->|HTTPS REST/JSON| APIGW["Amazon API Gateway"]

    subgraph REGION["AWS us-east-1 (Learner Lab)"]
        APIGW -->|invoke| L1["AWS Lambda<br/>API handlers"]
        L1 <-->|"PutItem (conditional) / GetItem / Query"| DDB[("Amazon DynamoDB<br/>Surveys · SurveyResponses")]

        EB["Amazon EventBridge<br/>schedule"] -.->|trigger| L2["AWS Lambda<br/>survey-export"]
        DDB -->|Scan / Query| L2
        L2 -->|PutObject JSON| S3R[("Amazon S3<br/>survey-raw-data-24110060")]
        S3R -->|crawl| GLUE["AWS Glue<br/>Crawler + Data Catalog"]
        GLUE -->|table schema| ATH["Amazon Athena<br/>SQL thống kê"]
        ATH -->|query output| S3A[("Amazon S3<br/>survey-athena-results-24110060")]
        L1 <-.->|"StartQueryExecution / GetQueryResults"| ATH

        IAM["IAM LabRole"] -.->|execution role| L1
        IAM -.->|execution role| L2
        IAM -.->|crawler role| GLUE
        L1 -.->|logs/metrics| CW["Amazon CloudWatch"]
        L2 -.->|logs/metrics| CW
        APIGW -.->|access logs| CW
    end
```

## Luồng dữ liệu

### ① Thu thập dữ liệu (OLTP)
1. Người tạo khảo sát dùng **Survey Builder** sinh ra JSON schema → `POST /surveys` → Lambda lưu vào bảng **`Surveys`**.
2. Người trả lời mở `GET /surveys/{id}` → frontend dựng form từ JSON schema.
3. Gửi bài `POST /surveys/{id}/responses` → Lambda validate theo schema rồi `PutItem` vào **`SurveyResponses`** với
   `ConditionExpression: attribute_not_exists(respondentKey)` → nếu đã tồn tại trả về **409 Conflict** (chống gửi trùng).

### ② Phân tích thống kê (OLAP)
4. **EventBridge** kích hoạt Lambda `survey-export` định kỳ → đọc phản hồi từ DynamoDB → ghi file JSON (mỗi dòng 1 bản ghi) vào `s3://survey-raw-data-24110060/responses/surveyId=<id>/`.
5. **Glue Crawler** quét S3 → tạo/cập nhật bảng trong Glue Data Catalog (`survey_db`).
6. `GET /surveys/{id}/results` → Lambda gọi **Athena** chạy SQL (đếm lượt, % từng đáp án…) → kết quả ghi ra `survey-athena-results-24110060` → trả JSON cho frontend vẽ **biểu đồ**.

### ③ Bảo mật & Giám sát
- Mọi Lambda và Glue Crawler dùng **`LabRole`** (Learner Lab không cho tạo role mới).
- Log/metric của API Gateway và Lambda đẩy về **CloudWatch** (Week 3: thêm alarm lỗi 5xx, dashboard).
- S3 bật *Block all public access*; API bật CORS cho domain frontend.

## Lịch sử phiên bản

| Version | Ngày | Thay đổi |
| :--- | :--- | :--- |
| v1 | 10/12/2026 | Sơ đồ ban đầu (Week 1) |
