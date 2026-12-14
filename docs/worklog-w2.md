## Worklog Tuần 2 (11/12/2026 – 18/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis  
**Repo:** https://github.com/MTien1105/AWS_OnlineSurveyPlatform  
**AWS Region:** `us-east-1` · **Tài khoản AWS chung:** `24110050` (`7851-5028-2795`)

### Tóm tắt thành viên & số giờ

| MSSV | Họ tên | Phần phụ trách Tuần 2 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| `24110050` | Phan Thế Quân (Nhóm trưởng) | JSON schema, Lambda (`create_survey`, `get_survey`, `submit_response`), API Gateway, test API | 8 *(đang cập nhật)* |
| `24110060` | Nguyễn Võ Mạnh Tiến | Lambda export DynamoDB -> S3, Glue Crawler, Athena thống kê, biểu đồ kết quả | *(chờ ghép)* |

---

### Sinh viên 24110050 – Phan Thế Quân (Tổng: 8 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 14/12 | Thống nhất dùng chung tài khoản AWS Learner Lab (`7851-5028-2795`, `us-east-1`) với 24110060; đối chiếu cấu trúc JSON với `sample-responses.json` | 1 | IAM, DynamoDB | `docs/plan-w2.md` | 2 thành viên trước đó tạo tài nguyên ở 2 acc riêng -> chốt dùng chung acc của 24110050 |
| 14/12 | Định nghĩa cấu trúc JSON Survey Builder (`surveyId`, `title`, `questions`, `options`) | 1 | - | `src/schemas/survey-schema.json` | *(cập nhật nếu có)* |
| 15/12 | Viết và triển khai 3 hàm Lambda (`create_survey`, `get_survey`, `submit_response`) dùng `LabRole`, xử lý chống nộp trùng (`409 Conflict`) | 2.5 | Lambda, DynamoDB | `src/api/`, `evidence/week2/` | *(cập nhật sau khi làm)* |
| 16/12 | Tạo HTTP API trên API Gateway (`POST /surveys`, `GET /surveys/{id}`, `POST /surveys/{id}/responses`), bật CORS và gắn route | 1.5 | API Gateway, Lambda | `evidence/week2/` | *(cập nhật sau khi làm)* |
| 17/12 | Test API bằng Postman/curl (tạo survey, nộp lần 1 thành công, nộp lần 2 bị chặn trùng), chụp ảnh evidence và tổng hợp worklog nộp bài | 2 | API Gateway, Lambda, DynamoDB | `evidence/week2/`, `docs/worklog-w2.md` | *(cập nhật sau khi làm)* |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 – Nguyễn Võ Mạnh Tiến (Tổng: ... giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 14/12 | Tạo mẫu `sample-responses.json` và thiết lập AWS Glue Crawler quét dữ liệu trên S3 | *(điền)* | S3, Glue | `src/schemas/sample-responses.json`, `evidence/week2/glue-crawler.png` | *(điền)* |
| *(điền)* | *(ghép worklog của 24110060 vào đây)* | | | | |
| **Total** | | **...** | | | |
