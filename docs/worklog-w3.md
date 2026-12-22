## Worklog Tuần 3 (18/12/2026 – 25/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis  
**Repo:** https://github.com/MTien1105/AWS_OnlineSurveyPlatform  
**AWS Region:** `us-east-1` · **Tài khoản AWS chung:** `24110050` (`7851-5028-2795`)

### Tóm tắt thành viên & số giờ

| MSSV | Họ tên | Phần phụ trách Tuần 3 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| `24110050` | Phan Thế Quân (Nhóm trưởng) | Web Frontend (`src/frontend/`), Security (Env vars, Input validation, API Throttling, Encryption), IaC (`infra/template.yaml`), `README.md`, test end-to-end | 8 |
| `24110060` | Nguyễn Võ Mạnh Tiến | S3 Security & Tags, Lambda `survey-get-results`, route `GET /results` & Live Charts, EventBridge Schedule (`survey-export-schedule`), cập nhật `infra/template.yaml`, Athena SQL, CloudWatch Dashboard & Alarm | 9 |

---

### Sinh viên 24110050 – Phan Thế Quân (Tổng: 8 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 22/12 | Xây dựng Web Frontend (`src/frontend/index.html`) cho phép tạo khảo sát và gửi câu trả lời gọi thẳng API Gateway; kiểm thử CORS và case chặn trùng `409 Conflict` trên trình duyệt | 3 | API Gateway, Lambda, DynamoDB | `src/frontend/index.html`, `evidence/week3/01-frontend-create-survey-201.png` .. `03-frontend-duplicate-409.png` | Trình duyệt gọi API qua HTTP local để kiểm tra CORS và xác nhận trả về `201` / `409` đúng |
| 22/12 | Rà soát bảo mật: cấu hình Environment variables trên Lambda (`SURVEYS_TABLE`, `RESPONSES_TABLE`, `RAW_BUCKET`), siết validate đầu vào, kiểm tra encryption mặc định của DynamoDB (`AWS-owned key`), bật Throttling trên API Gateway (`Rate=10`, `Burst=20`) và xác nhận dùng `LabRole` | 2.5 | Lambda, API Gateway, DynamoDB, IAM (`LabRole`) | `src/api/`, `src/analytics/export_to_s3.py`, `evidence/week3/04-lambda-env-vars.png`, `05-apigw-throttling.png`, `06-dynamodb-encryption.png` | `export_to_s3.py` còn hard-code tên bảng/bucket -> chuyển sang `os.environ.get(...)` |
| 22/12 | Viết template IaC AWS SAM/CloudFormation (`infra/template.yaml`) tham chiếu `LabRoleArn` (không tạo IAM role mới); cập nhật `README.md` hướng dẫn deploy & cleanup | 2.5 | CloudFormation / SAM, DynamoDB, S3, Lambda, API Gateway | `infra/template.yaml`, `README.md` | Tham chiếu `LabRoleArn` qua Parameter để tuân thủ giới hạn Learner Lab |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 – Nguyễn Võ Mạnh Tiến (Tổng: 9 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 21/12 | Kiểm tra bảo mật 2 S3 buckets (`Block all public access`, `SSE-S3`), sửa lại Tags đúng chuẩn (`Project`, `Owner`); tạo Lambda `survey-get-results` (dùng `LabRole`) kèm Environment variables | 3 | S3, Lambda (`LabRole`) | `evidence/week3/s3-raw-security.png`, `s3-results-security.png`, `lambda-get-results.png` | Tag S3 bị gộp nhầm 1 dòng `OnlineSurveyPlatform:24110060` -> xóa và thêm lại đúng 2 dòng `Project` và `Owner` |
| 22/12 | Hoàn thiện `src/analytics/get_results.py` đọc định dạng `answers` từ DynamoDB, chạy `export_survey_to_s3`, gắn route `GET /results` trên API Gateway, nối `src/charts/index.html` vẽ biểu đồ live và thêm câu SQL kiểm tra trùng lặp vào `queries.sql` | 2.5 | API Gateway (`GET /results`), Lambda (`export_survey_to_s3`, `survey-get-results`), S3, Athena | `src/analytics/get_results.py`, `src/analytics/queries.sql`, `src/charts/index.html`, `evidence/week3/live-charts.png` | Mở trực tiếp bằng `file://` bị trình duyệt chặn CORS (`Failed to fetch`) và nhầm ô Key/Value `S3_KEY` -> sửa lại env var, deploy code đọc `answers` và chạy qua `http://localhost:8000` |
| 22/12 | Thiết lập giám sát CloudWatch: tạo Dashboard `OnlineSurvey-Dashboard` (theo dõi `Invocations`, `Errors`, `Duration` của các Lambda `survey-*`) và Alarm `SurveyLambda-Errors-Alarm` (`Errors > 0` trong 5 phút) | 2.5 | CloudWatch (Dashboard, Alarm, Metrics), Lambda | `evidence/week3/cloudwatch-dashboard.png`, `cloudwatch-alarm.png` | Bỏ qua SNS Notification khi tạo Alarm để tránh phát sinh thêm dịch vụ ngoài phạm vi Learner Lab |
| 22/12 | Bổ sung theo góp ý GVHD: tạo EventBridge Schedule (`survey-export-schedule`, dùng `LabRole`) tự động gọi `export_survey_to_s3`, kiểm tra log tự chạy thành công trên CloudWatch, rồi chỉnh lại `rate(1 hour)`; bổ sung `ExportSchedule` và `GetResultsFunction` (`survey-get-results`) vào `infra/template.yaml` | 1 | EventBridge Scheduler, Lambda (`export_survey_to_s3`), CloudWatch Logs, CloudFormation/SAM | `infra/template.yaml`, `evidence/week3/eventbridge-schedule.png`, `evidence/week3/eventbridge-auto-run.png` | Giao diện mới EventBridge dùng *Scheduler → Schedules* (thay vì Rules) -> chọn `Use existing role: LabRole`, test với `rate(5 minutes)` xác nhận chạy tự động trên CloudWatch Logs rồi chuyển về `rate(1 hour)` khớp `template.yaml` |
| **Total** | | **9** | | | |
