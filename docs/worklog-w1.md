https://github.com/MTien1105/AWS_OnlineSurveyPlatform.git
## Worklog Tuần 1 (04/12/2026 – 11/12/2026)

### Sinh viên 24110050 – Phan Thế Quân

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 07/12 | Tìm hiểu API Gateway, Lambda, DynamoDB (chế độ On-demand, conditional write), CloudWatch và các giới hạn của Learner Lab | 3 | API Gateway, Lambda, DynamoDB, CloudWatch | `README.md` (mục 4) | Phân vân chọn Provisioned hay On-demand -> chọn On-demand vì giai đoạn đầu ít request, không tốn phí cố định |
| 08/12 | Thiết kế cấu trúc 2 bảng DynamoDB (`Surveys`, `SurveyResponses`) và cách chống gửi trùng bằng khóa `(surveyId, respondentKey)` | 1.5 | DynamoDB | `README.md` (mục 4) | - |
| 10/12 | Viết `README.md` (mô tả đề tài, quy tắc Tag, Region), `.gitignore` và sắp xếp lại thư mục repo | 1 | GitHub | `README.md`, `.gitignore` | Thư mục `evidence/Week1` bị lệch chữ hoa/thường so với link trên GitHub -> đổi lại thành `evidence/week1` |
| 10/12 | Vẽ sơ đồ kiến trúc v1 (API Gateway, Lambda, DynamoDB, S3, Glue, Athena, LabRole, CloudWatch) bằng draw.io | 1.5 | Tất cả dịch vụ AWS | `architecture/architecture-v1.drawio`, `architecture/architecture-v1.png` | Ban đầu export nhầm thành `architecture-v1.drawio.png` -> đổi lại thành `architecture-v1.png` |
| 10/12 | Tạo 2 bảng DynamoDB (`Surveys`, `SurveyResponses`) chế độ On-demand, gắn tag `Project` và `Owner` ở `us-east-1`, chụp ảnh minh chứng | 1 | DynamoDB | `evidence/week1/04-dynamodb-tables.jpg` .. `08-dynamodb-responses-tags.jpg` | - |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 - Nguyễn Võ Mạnh Tiến

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 07/12 | Nghiên cứu vai trò & giới hạn Learner Lab của S3, AWS Glue, Amazon Athena và `LabRole` | 4 | S3, Glue, Athena, IAM | `docs/services-analytics-notes.md` | Cần lưu ý giới hạn Glue (≤ 10 workers, concurrency 1) ➔ ghi chú vào tài liệu |
| 09/12 | Kiểm tra IAM `LabRole`; tạo 2 S3 buckets (`survey-raw-data-24110060`, `survey-athena-results-24110060`) & gắn Tags tại `us-east-1` | 2 | IAM (`LabRole`), S3 | `evidence/week1/01-iam-labrole.png`, `02-s3-buckets.png`, `03-s3-tags.png` | Tên S3 bucket phải duy nhất toàn cầu ➔ thêm MSSV `24110060` vào cuối tên bucket |
| 09/12 | Thiết lập GitHub nhóm, viết ghi chú phân tích & đẩy ảnh evidence lên Git | 2 | GitHub | Commit lên nhánh `main` trên repo nhóm | Gặp cảnh báo `LF will be replaced by CRLF` trên Windows ➔ kiểm tra lại file đã lưu và push thành công |
| **Total** | | **8** | | | |
