# Architecture v1

- [architecture-v1.drawio](architecture-v1.drawio): File nguồn vẽ trên draw.io (bộ icon AWS).
- [architecture-v1.png](architecture-v1.png): Ảnh xuất từ file draw.io.

## Sơ đồ tổng quan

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

## Luồng xử lý chính

1. **Tạo và lấy khảo sát:** Người tạo thiết kế form bằng Survey Builder sinh ra JSON schema, gọi `POST /surveys` để Lambda lưu vào bảng `Surveys`. Người trả lời mở `GET /surveys/{id}` để frontend render câu hỏi.
2. **Nộp bài và chống trùng:** Khi gửi `POST /surveys/{id}/responses`, Lambda kiểm tra dữ liệu rồi ghi vào `SurveyResponses` bằng `PutItem` kèm `ConditionExpression: attribute_not_exists(respondentKey)`. Nếu khóa này đã tồn tại thì trả về 409 Conflict.
3. **Export sang S3 và phân tích:** EventBridge chạy định kỳ kích hoạt Lambda `survey-export` đẩy dữ liệu phản hồi sang bucket `survey-raw-data-24110060`. Glue Crawler quét bucket này để cập nhật schema vào Glue Data Catalog (`survey_db`).
4. **Truy vấn thống kê:** Khi xem kết quả (`GET /surveys/{id}/results`), Lambda gọi Athena chạy SQL tính số lượng, tỷ lệ phần trăm từng đáp án (output lưu ở `survey-athena-results-24110060`) rồi trả về cho frontend vẽ biểu đồ.
5. **Phân quyền và giám sát:** Toàn bộ Lambda và Glue Crawler dùng `LabRole`. Log và metric của API Gateway, Lambda được ghi về CloudWatch.
