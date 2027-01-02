## Worklog Tuần 4 (25/12/2026 – 01/01/2027)

**Đề tài:** Online Survey Platform with Results Analysis  
**Repo:** https://github.com/MTien1105/AWS_OnlineSurveyPlatform  
**AWS Region:** `us-east-1` · **Tài khoản AWS chung:** `24110050` (`7851-5028-2795`)  
**Video Demo:** https://drive.google.com/file/d/1IM8-A3LhvrAO4xfzZb3ZQ4b8l8Emt9Ya/view?usp=sharing (**Thời lượng tổng: `07:57`**, đạt yêu cầu `≤ 10 phút`) · Bản lưu trong repo: `evidence/week4/OnlineSurveyPlatform_Demo_24110050_24110060.mp4` (25.67 MB)

> **Ghi chú về nhịp commit ngày 27/12:** Phần việc ngày `27/12` (cập nhật sơ đồ `architecture-v1.drawio`, hoàn thiện Báo cáo cuối kỳ và quay Video Demo Phần 1) được thực hiện cục bộ trên máy cá nhân và đẩy lên GitHub ngày `29/12` trong các commit `75b72bd` và `1c06558`. Nhóm rút kinh nghiệm giữ nhịp commit đều hơn theo từng ngày làm việc.

### Tóm tắt thành viên & số giờ

| MSSV | Họ tên | Phần phụ trách Tuần 4 | Tổng giờ |
| :--- | :--- | :--- | :---: |
| `24110050` | Phan Thế Quân (Nhóm trưởng) | Kiểm thử API/Frontend (`201`/`409`/`400`), quay Video Demo Phần 1, viết Báo cáo cuối kỳ (nửa đầu), Cleanup API Gateway/Lambda/DynamoDB, tổng hợp và nộp bài cuối kỳ | 8 |
| `24110060` | Nguyễn Võ Mạnh Tiến | Làm sạch S3 & kiểm thử luồng Analytics (Glue/Athena/Live Charts/CloudWatch), chụp minh chứng chi phí Learner Lab, quay Video Demo Phần 2, cập nhật sơ đồ kiến trúc, viết & hoàn thiện Báo cáo cuối kỳ, Cleanup S3/Glue/EventBridge/CloudWatch | 9 |

---

### Sinh viên 24110050 – Phan Thế Quân (Tổng: 8 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 26/12 | Kiểm thử tổng thể API (`POST /surveys`, `GET /surveys/{id}`, `POST /surveys/{id}/responses`, các ca `201`, `409`, `400`, Throttling) và ghi nhận kết quả vào ma trận kiểm thử | 2.5 | API Gateway (`OnlineSurveyAPI`), Lambda, DynamoDB | `src/frontend/index.html`, Báo cáo Mục 5.1 | Đảm bảo toàn bộ 5 ca API/Frontend đạt chuẩn và khớp với dữ liệu thực tế trên DynamoDB |
| 27/12 | Quay Video Demo Phần 1 (kiến trúc tổng quan, tạo khảo sát/nộp bài/chặn trùng `409` trên Frontend, giới thiệu `infra/template.yaml`) và rà soát phần đầu Báo cáo cuối kỳ | 3.5 | API Gateway, Lambda, DynamoDB, SAM (`infra/template.yaml`) | Video Demo Phần 1, Báo cáo Chương 1–4 | Rà soát thống nhất tên tài nguyên thật với nửa sau báo cáo |
| 29/12 | Phối hợp dọn dẹp tài nguyên phần API Gateway, 5 hàm Lambda của nhóm và 2 bảng DynamoDB (`Surveys`, `SurveyResponses`); kiểm tra danh sách trống, ghép video và đóng gói nộp bài | 2 | API Gateway, Lambda, DynamoDB | `evidence/week4/cleanup-api-lambda-ddb.png` | Bỏ qua 5 hàm mặc định của Learner Lab để không ảnh hưởng môi trường lab |
| **Total** | | **8** | | | |

---

### Sinh viên 24110060 – Nguyễn Võ Mạnh Tiến (Tổng: 9 giờ)

| Date | Task performed | Hours | AWS services / resources | Evidence (link / file) | Problems & how solved |
| :--- | :--- | :---: | :--- | :--- | :--- |
| 26/12 | Kiểm thử E2E luồng Analytics & Monitoring: xóa tệp mẫu `sample-responses.json` trên S3, chạy lại Glue Crawler `survey-responses-crawler`, cập nhật `src/analytics/queries.sql` truy vấn `answers.q1`, chạy Athena Query 1 (`465 ms`, `0.70 KB`) & Query 2 (`541 ms`, `0 rows` trùng), kiểm chứng Live Charts (`4 phản hồi`: `Hai long 50%`, `Rat hai long 50%`) và CloudWatch Dashboard | 3 | S3 (`survey-raw-data-team5060`), Glue, Athena, Lambda (`survey-get-results`), CloudWatch | `src/analytics/queries.sql`, `evidence/week4/athena-stats-final.png`, `athena-duplicate-check.png`, `live-charts-final.png`, `cloudwatch-metrics-test.png` | Tệp mẫu Tuần 2 (`sample-responses.json`) nằm chung thư mục `responses/` gây lệch thống kê -> xóa tệp mẫu, chạy lại Crawler và cập nhật `queries.sql` truy vấn `answers.q1` để khớp 100% Live Charts |
| 26/12 | Kiểm tra chi phí trên AWS Billing (Cost Explorer & Bills) và trang Launch AWS Academy Learner Lab (`Used $0.4 of $50`); quay Video Demo Phần 2 (Export S3, Glue/Athena, Live Charts, CloudWatch) | 2 | Billing / Cost Explorer, Learner Lab Portal, S3, Glue, Athena, CloudWatch | `evidence/week4/cost-explorer-blocked.png`, `bills.png`, `learner-lab-budget.png`, Video Demo Phần 2 | Cost Explorer và Bills báo `Access denied` do giới hạn Learner Lab -> chụp ảnh thông báo chặn quyền kèm ảnh số dư thực tế `$0.4 / $50` trên trang Launch Learner Lab |
| 27/12 | Hoàn thiện Báo cáo cuối kỳ (đúng khung 15–30 trang theo Rubric, đầy đủ 9 chương, đối chiếu số liệu thật và khai báo Appendix B) và cập nhật lại sơ đồ kiến trúc `architecture-v1.drawio` / `architecture-v1.png` khớp tên tài nguyên triển khai thật | 2.5 | Tài liệu & Sơ đồ kiến trúc AWS | `architecture/architecture-v1.drawio`, `architecture/architecture-v1.png`, Báo cáo cuối kỳ | Chuẩn hóa kích thước ảnh minh chứng, cập nhật mục lục tự động và sửa tên bucket/database/schedule trên sơ đồ cho khớp hệ thống thật |
| 29/12 | Dọn dẹp tài nguyên AWS theo đúng thứ tự: xóa EventBridge Schedule (`survey-export-schedule`), Glue Crawler & Database (`survey_analytics_db`), CloudWatch Alarm/Dashboard/Logs, làm rỗng (`Empty`) và xóa 2 S3 buckets (`survey-raw-data-team5060`, `survey-athena-results-team5060`), phối hợp dọn phần tài nguyên còn lại trên tài khoản chung rồi bấm `End Lab` | 1.5 | EventBridge Scheduler, Glue, CloudWatch, S3 | `evidence/week4/cleanup-s3.png`, `evidence/week4/cleanup-glue-eventbridge-cw.png` | S3 yêu cầu làm rỗng trước khi xóa -> thực hiện `Empty` (`permanently delete`) cho từng bucket rồi xóa sạch và chụp ảnh xác nhận `0` tài nguyên |
| **Total** | | **9** | | | |
