-- Thống kê số lượt chọn và tỷ lệ % từng đáp án theo câu hỏi
SELECT
  questionid,
  answer,
  COUNT(*) AS total_votes,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY questionid), 2) AS percentage
FROM responses
GROUP BY questionid, answer
ORDER BY total_votes DESC;

-- Kiểm tra phản hồi trùng lặp theo surveyId và respondentId (xác minh duplicate-response prevention)
SELECT
  surveyid,
  respondentid,
  COUNT(*) AS dup_count
FROM responses
GROUP BY surveyid, respondentid
HAVING COUNT(*) > 1;
