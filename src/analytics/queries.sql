SELECT
  questionid,
  answer,
  COUNT(*) AS total_votes,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY questionid), 2) AS percentage
FROM responses
GROUP BY questionid, answer
ORDER BY total_votes DESC;