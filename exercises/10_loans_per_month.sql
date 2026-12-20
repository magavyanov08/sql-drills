SELECT to_char(date_trunc('month', issued_at), 'YYYY-MM') AS month, count(*) AS loans
FROM loans
GROUP BY date_trunc('month', issued_at)
ORDER BY month;
