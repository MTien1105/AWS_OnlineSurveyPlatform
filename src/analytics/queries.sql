-- Thống kê số lượt chọn và tỷ lệ % từng đáp án (khớp schema thật answers.q1 từ DynamoDB export)
SELECT
  answers.q1 AS answer,
  COUNT(*) AS total_votes,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM responses
GROUP BY answers.q1
ORDER BY total_votes DESC;

-- Kiểm tra phản hồi trùng lặp theo (surveyid, respondentid) - xác minh duplicate-response prevention
SELECT
  surveyid,
  respondentid,
  COUNT(*) AS dup_count
FROM responses
GROUP BY surveyid, respondentid
HAVING COUNT(*) > 1;
