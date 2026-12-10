### Worklog Tuần 1 – Sinh viên *(MSSV)* – Phan Thế Quân (04/12/2026 – 11/12/2026)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 07/12 | Nghiên cứu API Gateway, Lambda, DynamoDB (capacity mode, conditional write), CloudWatch & giới hạn Learner Lab | 3 | API Gateway, Lambda, DynamoDB, CloudWatch | `README.md` (mục 4) | Phân vân Provisioned vs On-demand ➔ chọn On-demand vì lưu lượng thấp, không tốn phí cố định |
| 08/12 | Thiết kế data model DynamoDB (`Surveys`, `SurveyResponses`) & cơ chế chống gửi trùng (`surveyId` + `respondentKey`) | 1.5 | DynamoDB | `README.md` (mục 4) | – |
| 10/12 | Thiết lập `README.md` (mô tả đề tài, quy tắc Tag, Region), `.gitignore` & chuẩn hóa cấu trúc thư mục repo | 1 | GitHub | `README.md`, `.gitignore` | Thư mục `evidence/Week1` khác `week1` trên GitHub (phân biệt hoa/thường) ➔ đổi tên thống nhất `evidence/week1` |
| 10/12 | Vẽ Architecture Diagram v1 (API Gateway, Lambda, DynamoDB, S3, Glue, Athena, LabRole, CloudWatch) | 1.5 | Tất cả dịch vụ AWS | `architecture/architecture-v1.drawio`, `architecture/architecture-v1.png` | – |
| 10/12 | Tạo 2 bảng DynamoDB (`Surveys`, `SurveyResponses`, chế độ On-demand, gắn Tag `Project` & `Owner`) tại `us-east-1` & chụp ảnh evidence | 1 | DynamoDB | `evidence/week1/04-dynamodb-tables.png`, `05-dynamodb-surveys-settings.png`, `06-dynamodb-responses-settings.png` | *(điền nếu có)* |
| **Total** | | **8** | | | |
