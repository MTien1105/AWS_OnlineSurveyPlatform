# Kế hoạch Tuần 3 (18/12 – 25/12)

**Mục tiêu:** Integration, security, monitoring (CloudWatch), and automation/IaC where applicable.

## Việc chung đầu tuần
- Chốt luồng tích hợp end-to-end từ Web Frontend → API Gateway → Lambda → DynamoDB → S3 → Glue/Athena → Results Charts (thay thế dữ liệu tĩnh trong `src/charts/index.html` bằng dữ liệu thật qua API).
- Thống nhất chuẩn IaC (**AWS CloudFormation / SAM** trong `infra/`) dùng `LabRole` tại `us-east-1`, giữ nguyên tag `Project=OnlineSurveyPlatform`, `Owner=<MSSV>`.

## 24110050 – Phan Thế Quân (Nhóm trưởng)
- **Integration (Frontend + API):** Xây dựng giao diện web (Survey Builder + Form trả lời khảo sát) nối trực tiếp vào `OnlineSurveyAPI`; bổ sung endpoint `GET /surveys/{id}/results` lấy số liệu thống kê cho biểu đồ.
- **Security:** Cấu hình throttling/rate limit trên API Gateway, siết chặt CORS theo domain frontend, rà soát validate dữ liệu đầu vào trên Lambda.
- **Monitoring (CloudWatch):** Bật access logs cho API Gateway, tạo **CloudWatch Dashboard** và **CloudWatch Alarm** (cảnh báo lỗi 5xx / Lambda Errors).
- **Chụp ảnh minh chứng & tổng hợp:** Chụp ảnh CloudWatch, Security, test end-to-end vào `evidence/week3/`, tổng hợp `docs/worklog-w3.md` (≥ 8h/người) và nộp trước **25/12**.

## 24110060 – Nguyễn Võ Mạnh Tiến (Thành viên)
- **Integration & Automation (OLAP):** Thiết lập **Amazon EventBridge** lập lịch kích hoạt Lambda `survey-export-s3` định kỳ; kết nối `GET /surveys/{id}/results` với Amazon Athena và cập nhật `src/charts/index.html` hiển thị biểu đồ dữ liệu thật.
- **IaC (CloudFormation / SAM):** Viết template `infra/template.yaml` mô tả các tài nguyên cốt lõi (DynamoDB, S3, Lambda dùng `LabRole`, API Gateway) để dễ tái triển khai ở Phase 2–3.
- **Security & Monitoring:** Kiểm tra lại *Block all public access* trên 2 S3 buckets và theo dõi CloudWatch Logs của `survey-export-s3` / Glue Crawler.
- **Chụp ảnh minh chứng & Worklog:** Đẩy ảnh EventBridge, Athena API, IaC template lên `evidence/week3/` và gửi Worklog Tuần 3 (≥ 8h) cho nhóm trưởng.
