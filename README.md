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
- Glue: database `survey_analytics_db`, crawler `survey-responses-crawler`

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
| `survey-raw-data-team5060` | Chứa dữ liệu phản hồi export từ DynamoDB để Glue/Athena đọc |
| `survey-athena-results-team5060` | Lưu kết quả query từ Athena |

## 5. Hướng dẫn Deploy & Dọn dẹp (IaC)

Template AWS SAM / CloudFormation nằm tại [`infra/template.yaml`](infra/template.yaml), sử dụng trực tiếp **`LabRole`** có sẵn qua parameter `LabRoleArn` (không tạo mới IAM Role/User).

### Deploy bằng AWS SAM CLI (tại `us-east-1`)

```bash
sam build -t infra/template.yaml
sam deploy --stack-name online-survey-platform --region us-east-1 --resolve-s3 \
  --parameter-overrides LabRoleArn=arn:aws:iam::<ACCOUNT_ID>:role/LabRole
```

### Chạy Frontend cục bộ
Mở trực tiếp file [`src/frontend/index.html`](src/frontend/index.html) trên trình duyệt (hoặc chạy live server), nhập Invoke URL của API Gateway để tạo khảo sát và gửi phản hồi.

### Dọn dẹp tài nguyên (Cleanup)
Để tránh tốn budget Learner Lab sau khi kết thúc đồ án hoặc kiểm thử bằng stack mới:
1. Làm rỗng 2 S3 bucket (`survey-raw-data-team5060`, `survey-athena-results-team5060`) trước khi xóa stack.
2. Xóa CloudFormation stack:
   ```bash
   aws cloudformation delete-stack --stack-name online-survey-platform --region us-east-1
   ```
3. Kiểm tra lại trên Console (Lambda, API Gateway, DynamoDB, S3, Glue Crawler) đảm bảo không còn tài nguyên dư thừa và bấm **End Lab**.

## 6. Cấu trúc thư mục

```text
AWS_OnlineSurveyPlatform/
├── README.md
├── .gitignore
├── architecture/        # Sơ đồ kiến trúc (.drawio và .png)
├── infra/               # Template CloudFormation / SAM (template.yaml)
├── src/
│   ├── api/             # Lambda handlers (create_survey, get_survey, submit_response)
│   ├── analytics/       # Export DynamoDB -> S3, Athena SQL, get_results
│   ├── frontend/        # Web UI (Survey Builder & Form trả lời)
│   ├── charts/          # Biểu đồ kết quả (Chart.js)
│   └── schemas/         # JSON Schema & mẫu dữ liệu
├── evidence/week1..3/   # Ảnh chụp AWS Console theo từng tuần
└── docs/                # Kế hoạch tuần, worklog nhóm và ghi chú dịch vụ
```

## 7. Thành viên nhóm

| MSSV | Họ tên | Phần phụ trách chính |
| :--- | :--- | :--- |
| 24110060 | Nguyễn Võ Mạnh Tiến | S3, Glue, Athena, Export Lambda, Charts, kiểm tra LabRole |
| 24110050 | Phan Thế Quân | API Gateway, Lambda, DynamoDB, Frontend, IaC, kiến trúc, repo |

## 8. Khai báo sử dụng AI

Xem chi tiết mục khai báo AI trong báo cáo hàng tuần nộp trên hệ thống và các file `docs/worklog-w*.md`.
