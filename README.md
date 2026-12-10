# AWS Online Survey Platform with Results Analysis

Đồ án môn Cloud Computing (Đợt 2, HK1 2026-2027) - Nhóm đề tài Domain Apps  
GVHD: Huỳnh Xuân Phụng

## 1. Giới thiệu đề tài

Xây dựng nền tảng khảo sát trực tuyến chạy hoàn toàn Serverless trên AWS Academy Learner Lab:
- Tạo bài khảo sát từ JSON schema (tiêu đề, danh sách câu hỏi, loại câu hỏi, ràng buộc bắt buộc...).
- Thu thập câu trả lời qua API (API Gateway + Lambda + DynamoDB).
- Chống gửi trùng lặp bằng DynamoDB conditional write với khóa `(surveyId, respondentKey)`.
- Export dữ liệu phản hồi sang S3, dùng Glue Crawler tạo Data Catalog và chạy Athena SQL để thống kê kết quả.
- Vẽ biểu đồ thống kê (tỷ lệ đáp án, số lượt trả lời...).

Các dịch vụ AWS sử dụng: API Gateway, Lambda, DynamoDB, S3, Glue, Athena, CloudWatch, IAM (`LabRole`).

## 2. Sơ đồ kiến trúc

![Architecture v1](architecture/architecture-v1.png)

- File nguồn draw.io: [architecture/architecture-v1.drawio](architecture/architecture-v1.drawio)
- Mô tả luồng xử lý: [architecture/README.md](architecture/README.md)

## 3. Quy ước triển khai

### Region & IAM
- Triển khai duy nhất tại region **`us-east-1`** (US East - N. Virginia).
- Dùng **`LabRole`** (hoặc `LabInstanceProfile`) có sẵn của Learner Lab, không tạo mới IAM User hay IAM Role.

### Quy tắc gắn Tag
Mọi tài nguyên AWS khi tạo đều phải gắn đủ 2 tag:

| Key | Value | Ghi chú |
| :--- | :--- | :--- |
| `Project` | `OnlineSurveyPlatform` | Giữ nguyên chữ hoa/thường |
| `Owner` | MSSV người tạo | Ví dụ: `24110050`, `24110060` |

### Quy ước đặt tên
- Bảng DynamoDB: `Surveys`, `SurveyResponses`
- S3 bucket: `survey-<muc-dich>-<MSSV>` (ví dụ `survey-raw-data-24110060`)
- Lambda function: `survey-<chuc-nang>` (ví dụ `survey-submit-response`)
- Glue: database `survey_db`, crawler `survey-responses-crawler`

### Dọn dẹp & chi phí
- Kết thúc mỗi buổi làm việc nhớ bấm End Lab trên Learner Lab.
- Không tạo EC2 hay NAT Gateway để tránh tốn budget.

## 4. Thiết kế dữ liệu (Tuần 1)

| Bảng DynamoDB | Partition key | Sort key | Capacity | Mục đích |
| :--- | :--- | :--- | :--- | :--- |
| `Surveys` | `surveyId` (S) | - | On-demand | Lưu thông tin và JSON schema bài khảo sát |
| `SurveyResponses` | `surveyId` (S) | `respondentKey` (S) | On-demand | Lưu câu trả lời và kiểm tra trùng lặp |

| S3 bucket | Mục đích |
| :--- | :--- |
| `survey-raw-data-24110060` | Chứa dữ liệu phản hồi export từ DynamoDB để Glue/Athena đọc |
| `survey-athena-results-24110060` | Lưu kết quả query từ Athena |

## 5. Cấu trúc thư mục

```text
AWS_OnlineSurveyPlatform/
├── README.md
├── .gitignore
├── architecture/        # Sơ đồ kiến trúc (.drawio và .png)
├── evidence/week1/      # Ảnh chụp AWS Console theo từng tuần
└── docs/                # Worklog nhóm và ghi chú dịch vụ
```

## 6. Thành viên nhóm

| MSSV | Họ tên | Phần phụ trách chính | Worklog Tuần 1 |
| :--- | :--- | :--- | :--- |
| 24110060 | *(điền tên)* | S3, Glue, Athena, kiểm tra LabRole | [worklog-w1.md](docs/worklog-w1.md#sinh-viên-24110060) |
| 24110050 | Phan Thế Quân | API Gateway, Lambda, DynamoDB, kiến trúc, repo | [worklog-w1.md](docs/worklog-w1.md#sinh-viên-24110050--phan-thế-quân) |

## 7. Khai báo sử dụng AI

Trong Tuần 1, nhóm có dùng AI (Antigravity / ChatGPT) để tham khảo giới hạn dịch vụ trong Learner Lab, gợi ý cấu trúc thư mục repo, soạn nháp README và vẽ khung sơ đồ draw.io. Toàn bộ tài nguyên trên AWS Console đều do thành viên tự tạo và kiểm tra lại.
