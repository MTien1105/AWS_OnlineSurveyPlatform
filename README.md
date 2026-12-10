# AWS Online Survey Platform with Results Analysis

> **Môn học:** Cloud Computing – Đợt 2, HK1 2026-2027 · **Nhóm đề tài:** Domain Apps
> **GVHD:** Huỳnh Xuân Phụng · **Thời gian:** 4 tuần (Phase 1)

## 1. Mô tả đề tài

Xây dựng nền tảng **khảo sát trực tuyến** theo kiến trúc **Serverless** trên AWS Learner Lab, cho phép:

- **Tạo khảo sát** bằng *Survey Builder* – mỗi khảo sát được mô tả bằng một **JSON schema** (tiêu đề, danh sách câu hỏi, loại câu hỏi, ràng buộc bắt buộc…).
- **Thu thập phản hồi** qua REST API (**API Gateway + Lambda + DynamoDB**).
- **Chống gửi trùng** (duplicate-response prevention) bằng DynamoDB *conditional write* trên khóa `(surveyId, respondentKey)`.
- **Export dữ liệu sang S3** → **Glue Crawler** tạo Data Catalog → **Athena** chạy SQL thống kê.
- **Hiển thị biểu đồ kết quả** (tỷ lệ đáp án, số lượt phản hồi, phân bố theo thời gian…).

**Dịch vụ AWS sử dụng:** API Gateway, Lambda, DynamoDB, S3, Glue, Athena, CloudWatch, IAM (`LabRole`).

## 2. Kiến trúc

![Architecture v1](architecture/architecture-v1.png)

- File nguồn sơ đồ: [`architecture/architecture-v1.drawio`](architecture/architecture-v1.drawio) (mở bằng [draw.io](https://app.diagrams.net))
- Mô tả luồng dữ liệu: [`architecture/README.md`](architecture/README.md)

## 3. Quy ước triển khai (BẮT BUỘC)

### 3.1. Region

| Mục | Giá trị |
| :--- | :--- |
| Region | **`us-east-1`** (US East – N. Virginia) |
| IAM | Chỉ dùng **`LabRole`** / `LabInstanceProfile` có sẵn – **không tạo IAM User/Role** |

> Trước khi tạo bất kỳ tài nguyên nào, kiểm tra góc phải trên AWS Console đang ở **N. Virginia (us-east-1)**.

### 3.2. Quy tắc gắn Tag

Mọi tài nguyên AWS (DynamoDB, S3, Lambda, API Gateway, Glue, Athena workgroup…) phải gắn **đủ 2 tag**:

| Key | Value | Ví dụ |
| :--- | :--- | :--- |
| `Project` | `OnlineSurveyPlatform` (cố định, phân biệt hoa/thường) | `OnlineSurveyPlatform` |
| `Owner` | MSSV của người tạo tài nguyên | `24110060` |

### 3.3. Quy ước đặt tên tài nguyên

| Loại | Quy ước | Ví dụ |
| :--- | :--- | :--- |
| DynamoDB table | PascalCase | `Surveys`, `SurveyResponses` |
| S3 bucket | `survey-<mục-đích>-<MSSV>` (tên phải duy nhất toàn cầu) | `survey-raw-data-24110060` |
| Lambda function | `survey-<chức-năng>` | `survey-submit-response` |
| Glue database / crawler | `survey_db`, `survey-responses-crawler` | |

### 3.4. Dọn dẹp & chi phí

- Kết thúc mỗi buổi lab: **End Lab**, dừng/xóa tài nguyên không cần thiết (Glue crawler, Athena query…).
- Không tạo EC2/NAT Gateway (không cần cho kiến trúc serverless).
- Cuối đợt báo cáo chi phí tổng trong `docs/`.

## 4. Thiết kế dữ liệu (v1)

| Bảng DynamoDB | Partition key | Sort key | Capacity | Mục đích |
| :--- | :--- | :--- | :--- | :--- |
| `Surveys` | `surveyId` (S) | – | On-demand | Lưu thông tin & JSON schema khảo sát |
| `SurveyResponses` | `surveyId` (S) | `respondentKey` (S) | On-demand | Lưu phản hồi; khóa kết hợp dùng để chống gửi trùng |

| S3 bucket | Mục đích |
| :--- | :--- |
| `survey-raw-data-24110060` | Dữ liệu phản hồi export từ DynamoDB (nguồn cho Glue/Athena) |
| `survey-athena-results-24110060` | Kết quả truy vấn Athena |

## 5. Cấu trúc thư mục

```text
AWS_OnlineSurveyPlatform/
├── README.md               # Mô tả đề tài & quy ước
├── .gitignore
├── architecture/           # Sơ đồ kiến trúc (draw.io + PNG)
├── evidence/
│   └── week1/              # Ảnh chụp Console (Account ID, Region, thời gian)
└── docs/                   # Worklog, báo cáo tuần, ghi chú dịch vụ
```

## 6. Thành viên

| MSSV | Họ tên | Vai trò chính |
| :--- | :--- | :--- |
| 24110060 | *(điền)* | Lưu trữ & phân tích: S3, Glue, Athena, LabRole |
| `24110050` | Phan Thế Quân | API & dữ liệu: API Gateway, Lambda, DynamoDB, kiến trúc, repo |

## 7. Khai báo sử dụng AI

Xem mục **AI Usage** trong từng báo cáo tuần (`docs/worklog-week*.md`).
