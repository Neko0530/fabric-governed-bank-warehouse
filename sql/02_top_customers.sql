-- Top 10 customers by money spent (debits only), ranked with a window function.
SELECT TOP 10
    customers.customer_id,
    customers.first_name,
    customers.last_name,
    customers.segment,
    SUM(transactions.amount_inr) AS total_spend,
    RANK() OVER (ORDER BY SUM(transactions.amount_inr) DESC) AS spend_rank
FROM transactions
JOIN accounts  ON transactions.account_id = accounts.account_id
JOIN customers ON accounts.customer_id = customers.customer_id
WHERE transactions.direction = 'Debit'
GROUP BY customers.customer_id, customers.first_name, customers.last_name, customers.segment
ORDER BY total_spend DESC;
