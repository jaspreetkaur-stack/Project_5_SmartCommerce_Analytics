-- ==========================================
-- ReadyNest SmartCommerce Analytics
-- KPI Queries
-- ==========================================

-- Total Customers
SELECT COUNT(*) AS Total_Customers
FROM cleaned_customers;

-- Total Orders
SELECT COUNT(*) AS Total_Orders
FROM cleaned_orders;

-- Total Revenue
SELECT ROUND(SUM(payment_value),2) AS Total_Revenue
FROM cleaned_payments;

-- Average Payment
SELECT ROUND(AVG(payment_value),2) AS Average_Payment
FROM cleaned_payments;

-- Total Sellers
SELECT COUNT(*) AS Total_Sellers
FROM cleaned_sellers;

-- Total Reviews
SELECT COUNT(*) AS Total_Reviews
FROM cleaned_reviews;