SELECT transaction_id, COUNT(*) AS duplicate_count
FROM transactions GROUP BY transaction_id HAVING COUNT(*) > 1;

SELECT * FROM transactions
WHERE status NOT IN ('completed','pending','cancelled');

SELECT * FROM transactions
WHERE amount IS NULL OR amount < 0;

SELECT city, ROUND(SUM(amount),2) AS completed_revenue
FROM transactions WHERE status='completed'
GROUP BY city ORDER BY completed_revenue DESC;
