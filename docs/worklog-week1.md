# Báo cáo & Worklog Tuần 1 (04/12/2026 – 11/12/2026)

**Đề tài:** Online Survey Platform with Results Analysis (Domain Apps)
**GVHD:** Huỳnh Xuân Phụng · **Region:** `us-east-1` · **Tags:** `Project=OnlineSurveyPlatform`, `Owner=<MSSV>`

| MSSV | Họ tên | Vai trò Tuần 1 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| 24110060 | *(điền)* | Nghiên cứu S3/Glue/Athena/LabRole, tạo S3 buckets | 8 *(cần bổ sung 1h, xem 3.1)* |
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

## 3. Worklog chi tiết

### 3.1. Sinh viên 24110060

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 07/12 | Nghiên cứu vai trò & giới hạn Learner Lab của S3, AWS Glue, Amazon Athena và `LabRole` | 3 | S3, Glue, Athena, IAM | [`docs/services-analytics-notes.md`](services-analytics-notes.md) | Cần lưu ý giới hạn Glue (≤ 10 workers, concurrency 1) ➔ ghi chú vào tài liệu |
| 09/12 | Kiểm tra IAM `LabRole`; tạo 2 S3 buckets & gắn Tags tại `us-east-1` | 2 | IAM (`LabRole`), S3 | `evidence/week1/01-iam-labrole.png`, `02-s3-buckets.png`, `03-s3-tags.png` | Tên S3 bucket phải duy nhất toàn cầu ➔ thêm MSSV vào cuối tên bucket |
| 09/12 | Thiết lập GitHub nhóm, viết ghi chú phân tích & đẩy ảnh evidence lên Git | 2 | GitHub | Commit trên nhánh `main` | Cảnh báo `LF will be replaced by CRLF` trên Windows ➔ kiểm tra lại file và push thành công |
| *(điền)* | ⚠️ *Bản gốc ghi tổng 8h nhưng các dòng chỉ cộng được 7h – 24110060 bổ sung công việc còn thiếu (≥ 1h)* | *(1)* | | | |
| **Total** | | **7 + ?** | | | |

### 3.2. Sinh viên *(MSSV)* – Phan Thế Quân

> ⚠️ Chỉnh lại ngày / số giờ / vấn đề gặp phải cho đúng thực tế trước khi nộp.

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 07/12 | Nghiên cứu API Gateway, Lambda, DynamoDB (capacity mode, conditional write), CloudWatch; giới hạn Learner Lab | 3 | API Gateway, Lambda, DynamoDB, CloudWatch | Ghi chú trong [README](../README.md) mục 4 | Phân vân Provisioned vs On-demand ➔ chọn On-demand vì lưu lượng thấp, không tốn phí cố định |
| 08/12 | Thiết kế data model DynamoDB & cơ chế chống gửi trùng (`surveyId` + `respondentKey`) | 1.5 | DynamoDB | [README](../README.md) mục 4 | – |
| 10/12 | Viết `README.md` (mô tả đề tài, quy tắc Tag, Region), `.gitignore`; chuẩn hóa cấu trúc repo | 1 | GitHub | `README.md`, `.gitignore` | Thư mục `evidence/Week1` khác `week1` (GitHub phân biệt hoa/thường) ➔ đổi tên thống nhất `evidence/week1` |
| 10/12 | Vẽ Architecture Diagram v1 trên draw.io | 1.5 | Tất cả dịch vụ | [`architecture/`](../architecture/) | – |
| 10/12 | Tạo bảng `Surveys`, `SurveyResponses` (On-demand, Tag) tại `us-east-1`; chụp evidence | 1 | DynamoDB | `evidence/week1/04..06-*.png` | *(điền nếu có)* |
| **Total** | | **8** | | | |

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
