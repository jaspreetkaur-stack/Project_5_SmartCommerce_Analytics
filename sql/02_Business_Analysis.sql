-- ==========================================
-- ReadyNest SmartCommerce Analytics
-- Business Analysis Queries
-- ==========================================

-- Top 10 Highest Payments
SELECT *
FROM cleaned_payments
ORDER BY payment_value DESC
LIMIT 10;

-- Order Status Distribution
SELECT order_status,
COUNT(*) AS Total_Orders
FROM cleaned_orders
GROUP BY order_status
ORDER BY Total_Orders DESC;

-- Average Review Score
SELECT
ROUND(AVG(review_score),2) AS Average_Review
FROM cleaned_reviews;

-- Review Score Distribution
SELECT review_score,
COUNT(*) AS Total
FROM cleaned_reviews
GROUP BY review_score
ORDER BY review_score DESC;

-- Payment Type Distribution
SELECT payment_type,
COUNT(*) AS Total
FROM cleaned_payments
GROUP BY payment_type
ORDER BY Total DESC;

-- Orders by Year
SELECT
YEAR(order_purchase_timestamp) AS Order_Year,
COUNT(*) AS Total_Orders
FROM cleaned_orders
GROUP BY YEAR(order_purchase_timestamp)
ORDER BY Order_Year;

-- Monthly Orders
SELECT
MONTH(order_purchase_timestamp) AS Month,
COUNT(*) AS Orders
FROM cleaned_orders
GROUP BY MONTH(order_purchase_timestamp)
ORDER BY Month;