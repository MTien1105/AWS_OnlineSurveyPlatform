# Ghi chú kiến trúc Lưu trữ, Phân tích & Phân quyền (Tuần 1)

**Đề tài:** Online Survey Platform with Results Analysis  
**Sinh viên phụ trách phần này:** 24110060  
**Region triển khai:** `us-east-1` (US East - N. Virginia)

---

## 1. Lý do lựa chọn các dịch vụ AWS (Lưu trữ & Phân tích)

### 1.1. Amazon S3 (Simple Storage Service)
- **Vai trò trong hệ thống:**
  - `survey-raw-data-24110060`: Lưu trữ dữ liệu phản hồi khảo sát được export từ DynamoDB (định dạng JSON/CSV) để phục vụ phân tích thống kê, đồng thời có thể lưu trữ JSON schema của khảo sát.
  - `survey-athena-results-24110060`: Lưu trữ kết quả đầu ra của các câu truy vấn SQL từ Amazon Athena.
- **Lý do chọn:** Chi phí lưu trữ thấp, độ bền cao, tích hợp trực tiếp với AWS Glue và Amazon Athena mà không cần quản lý máy chủ hay ổ đĩa EBS.
- **Bảo mật:** Bật mặc định *Block all public access* cho cả 2 buckets.

### 1.2. AWS Glue (Crawler & Data Catalog)
- **Vai trò trong hệ thống:** Sử dụng **Glue Crawler** để tự động quét cấu trúc dữ liệu (JSON/CSV) trong bucket `survey-raw-data-24110060` và tạo/cập nhật metadata bảng vào **Glue Data Catalog**.
- **Lý do chọn:** Không cần định nghĩa thủ công schema phức tạp khi cấu trúc câu hỏi khảo sát thay đổi; dữ liệu được đồng bộ tự động để Athena đọc trực tiếp.

### 1.3. Amazon Athena
- **Vai trò trong hệ thống:** Thực thi các câu truy vấn SQL trực tiếp trên dữ liệu nằm ở S3 (thông qua Glue Data Catalog) để tính toán số liệu thống kê (tổng lượt phản hồi, tỷ lệ chọn đáp án, phân bố theo câu hỏi) phục vụ vẽ biểu đồ kết quả.
- **Lý do chọn:** Hoàn toàn Serverless (không cần dựng database server hay cụm cluster tốn kém), chỉ trả phí theo dung lượng dữ liệu được quét khi chạy truy vấn.

---

## 2. Tuân thủ giới hạn AWS Academy Learner Lab

1. **Phân quyền (IAM):**
   - Learner Lab không cho phép tạo mới IAM User, Group hoặc Role.
   - Toàn bộ các dịch vụ (Lambda, Glue Crawler, Athena) sẽ sử dụng **`LabRole`** có sẵn. Đã kiểm tra quyền của `LabRole` trên IAM Console.
2. **Region & Giới hạn tài nguyên:**
   - Chỉ triển khai trên Region **`us-east-1`**.
   - **AWS Glue:** Tuân thủ giới hạn tối đa `≤ 10 workers`, `concurrency = 1`.
   - **Tối ưu chi phí:** Sử dụng kiến trúc hoàn toàn Serverless (S3, Glue, Athena, Lambda, DynamoDB On-demand), không tạo EC2 hay NAT Gateway để tránh phát sinh chi phí theo giờ làm cạn budget Learner Lab.
3. **Quy tắc gắn nhãn (Tagging):**
   - Tất cả tài nguyên khởi tạo đều gắn đủ 2 tag:
     - `Project`: `OnlineSurveyPlatform`
     - `Owner`: `24110060` (hoặc MSSV người tạo)

---

## 3. Tài nguyên nền tảng đã khởi tạo ở Tuần 1

| Dịch vụ | Tên tài nguyên | Region | Tags | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| IAM | `LabRole` | Global | *(Có sẵn)* | Đã kiểm tra danh sách quyền |
| S3 | `survey-raw-data-24110060` | `us-east-1` | `Project=OnlineSurveyPlatform`, `Owner=24110060` | Bucket lưu dữ liệu export |
| S3 | `survey-athena-results-24110060` | `us-east-1` | `Project=OnlineSurveyPlatform`, `Owner=24110060` | Bucket lưu kết quả query Athena |