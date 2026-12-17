## Worklog Tuần 2 (11/12/2026 – 18/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis  
**Repo:** https://github.com/MTien1105/AWS_OnlineSurveyPlatform  
**AWS Region:** `us-east-1` · **Tài khoản AWS chung:** `24110050` (`7851-5028-2795`)

### Tóm tắt thành viên & số giờ

| MSSV | Họ tên | Phần phụ trách Tuần 2 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| `24110050` | Phan Thế Quân (Nhóm trưởng) | JSON schema, Lambda (`create_survey`, `get_survey`, `submit_response`), API Gateway, test API | 8 |
| `24110060` | Nguyễn Võ Mạnh Tiến | Lambda export DynamoDB -> S3, Glue Crawler, Athena thống kê, biểu đồ kết quả | 8.5 |

---

### Sinh viên 24110050 – Phan Thế Quân (Tổng: 8 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 14/12 | Thống nhất dùng chung tài khoản AWS Learner Lab (`7851-5028-2795`, `us-east-1`) với 24110060; đối chiếu cấu trúc JSON với `sample-responses.json` | 1 | IAM, DynamoDB | `docs/plan-w2.md` | 2 thành viên trước đó tạo tài nguyên ở 2 acc riêng -> chốt dùng chung acc của 24110050 |
| 14/12 | Định nghĩa cấu trúc JSON Survey Builder (`surveyId`, `title`, `questions`, `options`) | 1 | - | `src/schemas/survey-schema.json` | |
| 15/12 | Tạo và test 3 hàm Lambda (`survey-create-survey`, `survey-get-survey`, `survey-submit-response`) trên AWS Console (`us-east-1`, `LabRole`, gắn Tag), kiểm tra chặn trùng `409 Conflict` | 2.5 | Lambda, DynamoDB | `src/api/`, `evidence/week2/01-lambda-functions.jpg` .. `03-lambda-tags.jpg` | Bị lỗi `iam:CreateRole` do mặc định tạo role mới -> chuyển sang chọn `LabRole` trong mục Additional settings |
| 16/12 | Tạo HTTP API (`OnlineSurveyAPI`) trên API Gateway, gắn 3 route, bật CORS, gắn Tag; test end-to-end qua CloudShell (`201`, `200`, `409 Conflict`) và kiểm tra dữ liệu thật trong DynamoDB | 3.5 | API Gateway, Lambda, DynamoDB, CloudShell | `evidence/week2/04-apigw-routes-1.jpg` .. `10-dynamodb-responses-items.jpg` | Dùng `curl.exe` trong bash bị lỗi -> dùng `curl` trực tiếp trên AWS CloudShell |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 – Nguyễn Võ Mạnh Tiến (Tổng: 8.5 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 14/12 | Chuyển sang acc AWS chung (`us-east-1`), tạo lại 2 S3 buckets gắn Tags, tạo file JSON Lines mẫu & chạy AWS Glue Crawler (dùng `LabRole`) | 2.5 | S3, AWS Glue (Database, Crawler), IAM (`LabRole`) | `src/schemas/sample-responses.json`, `evidence/week2/glue-crawler.png` | S3 trùng tên toàn cầu với acc cũ ➔ đổi thành `survey-raw-data-team5060` & `survey-athena-results-team5060`; giao diện Glue mới nằm trong *Catalog explorer* |
| 15/12 | Cấu hình Query result location cho Amazon Athena và chạy SQL thống kê số lượt & tỷ lệ % từng đáp án | 2.5 | Amazon Athena, S3 | `src/analytics/queries.sql`, `evidence/week2/athena-settings.png`, `athena-results.png` | Cần trỏ Output location về S3 trước khi chạy query ➔ cấu hình trong tab Settings của Athena |
| 16/12 | Tạo Lambda `survey-export-s3` đọc DynamoDB xuất JSON Lines sang S3 và tạo giao diện biểu đồ Results Charts (Chart.js) | 2.5 | Lambda (`LabRole`), DynamoDB, S3 | `src/analytics/export_to_s3.py`, `src/charts/index.html`, `evidence/week2/lambda-export.png`, `results-charts.png` | Giao diện Lambda đổi sang *Event Functions* và kiểu `Decimal` của DynamoDB không xuất JSON trực tiếp được ➔ chọn `LabRole` và ép kiểu sang `int`/`float` |
| 17/12 | Rà soát lại code, ảnh evidence trên GitHub, hoàn thiện Worklog & gửi trưởng nhóm tổng hợp nộp bài | 1 | GitHub | Commit trên nhánh `main` | Kiểm tra ảnh chụp đủ Account ID, `us-east-1`, ngày giờ khớp với từng ngày trong Worklog |
| **Total** | | **8.5** | | | |
