# Báo cáo & Worklog Tuần 1 (04/12/2026 – 11/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis (Domain Apps)
**GVHD:** Huỳnh Xuân Phụng · **Region:** `us-east-1` · **Tags:** `Project=OnlineSurveyPlatform`, `Owner=<MSSV>`

| MSSV | Họ tên | Vai trò Tuần 1 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| 24110060 | *(điền)* | Nghiên cứu S3/Glue/Athena/LabRole, tạo S3 buckets | 8 *(cần bổ sung 1h trong `worklog-24110060-w1.md`)* |
| *(điền MSSV)* | Phan Thế Quân | Thiết lập repo, kiến trúc v1, thiết kế & tạo bảng DynamoDB | 8 |
| **Tổng nhóm** | | | **16** |

---

## 1. Mục tiêu Tuần 1

- [x] Tìm hiểu các dịch vụ: API Gateway, Lambda, DynamoDB, S3, Glue, Athena, CloudWatch, IAM `LabRole`.
- [x] Thiết kế kiến trúc & vẽ **Architecture Diagram v1**.
- [x] Thiết lập nền tảng: repo Git (README, `.gitignore`), kiểm tra `LabRole`, tạo S3 buckets, tạo bảng DynamoDB.
- [x] Áp dụng quy tắc Tag `Project` / `Owner` cho mọi tài nguyên tại `us-east-1`.

## 2. Kết quả đạt được

| Hạng mục | Kết quả | Minh chứng |
| :--- | :--- | :--- |
| Repo & quy ước | `README.md` (mô tả đề tài, quy tắc Tag, Region), `.gitignore` | [README.md](../README.md) |
| Kiến trúc v1 | Sơ đồ đủ API Gateway, Lambda, DynamoDB, S3, Glue, Athena, LabRole, CloudWatch | [architecture/](../architecture/) |
| IAM | Kiểm tra quyền `LabRole` (không tạo IAM User/Role) | `evidence/week1/01-iam-labrole.png` |
| S3 | `survey-raw-data-24110060`, `survey-athena-results-24110060` (Block public access, có Tag) | `evidence/week1/02-s3-buckets.png`, `03-s3-tags.png` |
| DynamoDB | `Surveys` (PK `surveyId`), `SurveyResponses` (PK `surveyId`, SK `respondentKey`), **On-demand**, có Tag | `evidence/week1/04-dynamodb-tables.png`, `05-dynamodb-surveys-settings.png`, `06-dynamodb-responses-settings.png` |

### Danh sách tài nguyên AWS đã tạo

| Dịch vụ | Tên | Region | Cấu hình | Tags | Người tạo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S3 | `survey-raw-data-24110060` | us-east-1 | Block all public access | Project, Owner | 24110060 |
| S3 | `survey-athena-results-24110060` | us-east-1 | Block all public access | Project, Owner | 24110060 |
| DynamoDB | `Surveys` | us-east-1 | On-demand, PK `surveyId` (S) | Project, Owner | *(MSSV)* |
| DynamoDB | `SurveyResponses` | us-east-1 | On-demand, PK `surveyId` (S), SK `respondentKey` (S) | Project, Owner | *(MSSV)* |

---

## 3. Worklog chi tiết (tách riêng theo thành viên)

- **Sinh viên 24110060:** [`docs/worklog-24110060-w1.md`](worklog-24110060-w1.md) *(bảng gốc ghi tổng 8h nhưng các dòng hiện cộng được 7h — cần bổ sung thêm 1h)*
- **Sinh viên *(MSSV)* – Phan Thế Quân:** [`docs/worklog-MSSV-w1.md`](worklog-MSSV-w1.md) *(8h — đổi `MSSV` thành mã số sinh viên của bạn)*

---

## 4. Khó khăn & hướng xử lý

| Vấn đề | Hướng xử lý |
| :--- | :--- |
| Learner Lab không cho tạo IAM Role | Dùng `LabRole` cho Lambda & Glue Crawler |
| Tên S3 bucket phải duy nhất toàn cầu | Thêm hậu tố MSSV |
| Session Learner Lab hết hạn sau ~4h | Lưu cấu hình vào repo, End Lab sau mỗi buổi |

## 5. Kế hoạch Tuần 2

- Viết Lambda: `POST /surveys`, `GET /surveys/{id}`, `POST /surveys/{id}/responses` (có chống trùng), tích hợp API Gateway.
- Lambda `survey-export` (DynamoDB → S3), tạo Glue database + crawler, chạy thử Athena query.
- Test từng thành phần (Postman/curl, CloudWatch Logs) và chụp evidence.

## 6. Chi phí

Tuần 1 chỉ tạo S3 bucket rỗng và bảng DynamoDB On-demand không có traffic ➔ chi phí ≈ **\$0**. *(Chụp màn hình budget Learner Lab nếu cần.)*

## 7. Khai báo sử dụng AI (AI Usage)

| Công cụ | Phần được hỗ trợ | Mức độ | Người kiểm tra lại |
| :--- | :--- | :--- | :--- |
| Antigravity (AI coding assistant) | Giải thích đề tài; soạn khung `README.md`, `.gitignore`, sơ đồ `architecture-v1.drawio` / Mermaid, mẫu báo cáo này | Sinh bản nháp, nhóm chỉnh sửa | *(MSSV)* |
| *(điền nếu có, VD: ChatGPT)* | *(VD: tìm hiểu giới hạn Glue trong Learner Lab)* | Tham khảo | 24110060 |

> Toàn bộ tài nguyên AWS (S3, DynamoDB) được tạo **thủ công trên AWS Console Learner Lab** bởi thành viên nhóm; AI không truy cập tài khoản AWS. Nhóm hiểu và giải thích được mọi cấu hình trong repo.
