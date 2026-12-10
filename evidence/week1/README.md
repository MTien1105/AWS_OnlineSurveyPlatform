# Evidence – Week 1

Mỗi ảnh **bắt buộc** thấy rõ: **Account ID** · **Region (N. Virginia / us-east-1)** · **thời gian chụp** (đồng hồ hệ thống).

| File | Nội dung | Người chụp | Trạng thái |
| :--- | :--- | :--- | :---: |
| `01-iam-labrole.png` | IAM → Roles → `LabRole` (permissions) | 24110060 | ✅ |
| `02-s3-buckets.png` | S3 → danh sách 2 buckets | 24110060 | ✅ |
| `03-s3-tags.png` | S3 bucket → Properties → Tags | 24110060 | ✅ |
| `04-dynamodb-tables.png` | DynamoDB → Tables: `Surveys`, `SurveyResponses` ở trạng thái **Active** | *(MSSV)* | ⬜ |
| `05-dynamodb-surveys-settings.png` | `Surveys` → Additional settings: **On-demand** + Tags `Project`/`Owner` | *(MSSV)* | ⬜ |
| `06-dynamodb-responses-settings.png` | `SurveyResponses` → Partition/Sort key, **On-demand**, Tags | *(MSSV)* | ⬜ |
