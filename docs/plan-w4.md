# Kế hoạch Tuần 4 (25/12/2026 – 01/01/2027)

**Mục tiêu:** Overall testing, cost review & optimization, resource cleanup, final report, and demo video (≤ 10 phút).  
**Thứ tự bắt buộc:** Kiểm thử (Test) ➔ Quay Video Demo live trên AWS ➔ Chụp Cost Explorer ➔ Dọn dẹp (Cleanup) tài nguyên sau cùng.

## Việc chung của nhóm
- Kiểm thử toàn bộ hệ thống end-to-end (tạo khảo sát ➔ gửi phản hồi ➔ chặn trùng `409` ➔ export S3 ➔ Glue/Athena ➔ Live Charts ➔ CloudWatch) và đo số liệu thực tế.
- Quay **Demo video (≤ 10 phút)** chạy live trên AWS (cả 2 thành viên cùng trình bày).
- Viết **Báo cáo cuối kỳ (15–30 trang, PDF/DOCX)**, hoàn thiện **AI Usage Declaration (Appendix B)**, bảng **Team Contribution**, đủ 4 tuần **Worklog (≥ 8h/tuần/người)** và đóng gói thư mục `P<ProjectNo>_24110050_24110060`.

## 24110050 – Phan Thế Quân (Nhóm trưởng)
- **Testing (API & Frontend):** Thực hiện bộ test case (`201`, `409`, `400`, độ trễ API, kiểm tra Throttling) và ghi nhận bảng kết quả phân tích.
- **Demo video (Phần 1 – ~5 phút):** Trình bày kiến trúc, Frontend tạo khảo sát/nộp bài/chặn trùng và giới thiệu `infra/template.yaml`.
- **Báo cáo cuối kỳ (Nửa đầu):** Viết Introduction, Architecture (đối chiếu giới hạn Learner Lab), Implementation (API/DynamoDB/Frontend/IaC), Security.
- **Cleanup & Nộp bài:** Xóa API Gateway, Lambda, DynamoDB sau khi quay xong demo + chụp ảnh chứng minh; ghép báo cáo, video, `docs/worklog-w4.md` và nộp trước **01/01**.

## 24110060 – Nguyễn Võ Mạnh Tiến (Thành viên)
- **Testing & Monitoring (Analytics & CloudWatch):** Test luồng `survey-export-to-s3` ➔ Glue Crawler ➔ Athena SQL (kèm câu kiểm tra trùng lặp) ➔ Live Charts (`GET /results`); chụp ảnh CloudWatch Dashboard, Logs & Alarm sau khi test.
- **Cost Report & Cleanup:** Chụp ảnh **Cost Explorer** theo Service và Tag (`Project=OnlineSurveyPlatform`), viết phân tích tối ưu chi phí; sau khi quay xong demo, làm rỗng và xóa 2 S3 buckets, Glue Crawler/Database, CloudWatch Dashboard & Alarm + chụp ảnh bằng chứng vào `evidence/week4/`.
- **Demo video (Phần 2 – ~4–5 phút):** Trình bày luồng Export S3, Glue/Athena SQL, Live Charts cập nhật dữ liệu thật và giám sát CloudWatch.
- **Báo cáo cuối kỳ (Nửa sau) & Worklog:** Viết Implementation (S3/Glue/Athena/Charts), Testing & Monitoring, Cost & Cleanup, Problems met & lessons learned; cập nhật `docs/worklog-w4.md` (≥ 8h) và push Git.

