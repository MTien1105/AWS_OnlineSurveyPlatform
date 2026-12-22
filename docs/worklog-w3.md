## Worklog Tuần 3 (18/12/2026 – 25/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis  
**Repo:** https://github.com/MTien1105/AWS_OnlineSurveyPlatform  
**AWS Region:** `us-east-1` · **Tài khoản AWS chung:** `24110050` (`7851-5028-2795`)

### Tóm tắt thành viên & số giờ

| MSSV | Họ tên | Phần phụ trách Tuần 3 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| `24110050` | Phan Thế Quân (Nhóm trưởng) | Web Frontend (`src/frontend/`), Security (Env vars, Input validation, API Throttling, Encryption), IaC (`infra/template.yaml`), `README.md`, test end-to-end | 8 |
| `24110060` | Nguyễn Võ Mạnh Tiến | S3 Security, Lambda `get_results`, EventBridge, kết nối Charts + Athena, CloudWatch Monitoring | *(chờ ghép)* |

---

### Sinh viên 24110050 – Phan Thế Quân (Tổng: 8 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 22/12 | Xây dựng Web Frontend (`src/frontend/index.html`) cho phép tạo khảo sát và gửi câu trả lời gọi thẳng API Gateway; kiểm thử CORS và case chặn trùng `409 Conflict` trên trình duyệt | 3 | API Gateway, Lambda, DynamoDB | `src/frontend/index.html`, `evidence/week3/01-frontend-create-survey-201.png` .. `03-frontend-duplicate-409.png` | Trình duyệt gọi API qua HTTP local để kiểm tra CORS và xác nhận trả về `201` / `409` đúng |
| 22/12 | Rà soát bảo mật: cấu hình Environment variables trên Lambda (`SURVEYS_TABLE`, `RESPONSES_TABLE`, `RAW_BUCKET`), siết validate đầu vào, kiểm tra encryption mặc định của DynamoDB (`AWS-owned key`), bật Throttling trên API Gateway (`Rate=10`, `Burst=20`) và xác nhận dùng `LabRole` | 2.5 | Lambda, API Gateway, DynamoDB, IAM (`LabRole`) | `src/api/`, `src/analytics/export_to_s3.py`, `evidence/week3/04-lambda-env-vars.png`, `05-apigw-throttling.png`, `06-dynamodb-encryption.png` | `export_to_s3.py` còn hard-code tên bảng/bucket -> chuyển sang `os.environ.get(...)` |
| 22/12 | Viết template IaC AWS SAM/CloudFormation (`infra/template.yaml`) tham chiếu `LabRoleArn` (không tạo IAM role mới); cập nhật `README.md` hướng dẫn deploy & cleanup | 2.5 | CloudFormation / SAM, DynamoDB, S3, Lambda, API Gateway | `infra/template.yaml`, `README.md` | Tham chiếu `LabRoleArn` qua Parameter để tuân thủ giới hạn Learner Lab |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 – Nguyễn Võ Mạnh Tiến (Tổng: ... giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 21/12 | Kiểm tra bảo mật 2 S3 buckets (Block all public access, encryption) và tạo Lambda `survey-get-results` | *(điền)* | S3, Lambda (`LabRole`) | `src/analytics/get_results.py`, `evidence/week3/s3-raw-security.png`, `s3-results-security.png`, `lambda-get-results.png` | *(điền)* |
| *(điền)* | *(ghép worklog phần còn lại của 24110060 vào đây)* | | | | |
| **Total** | | **...** | | | |
