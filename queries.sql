-- ============================================================
-- Sales & Customer Data Analytics Dashboard
-- SQL Queries for Data Extraction and Analysis
-- Author: Manya H B | 1RF23CS091
-- ============================================================

-- -------------------------------------------------------
-- 1. TOTAL REVENUE, PROFIT AND ORDERS (OVERVIEW KPIs)
-- -------------------------------------------------------
SELECT
    COUNT(DISTINCT order_id)        AS total_orders,
    COUNT(DISTINCT customer_id)     AS total_customers,
    ROUND(SUM(sales), 2)            AS total_revenue,
    ROUND(SUM(profit), 2)           AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
FROM sales;

-- -------------------------------------------------------
-- 2. MONTHLY REVENUE TREND
-- -------------------------------------------------------
SELECT
    DATE_FORMAT(order_date, '%Y-%m')    AS month,
    ROUND(SUM(sales), 2)                AS monthly_revenue,
    ROUND(SUM(profit), 2)               AS monthly_profit,
    COUNT(DISTINCT order_id)            AS orders
FROM sales
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY month;

-- -------------------------------------------------------
-- 3. REVENUE & PROFIT BY PRODUCT CATEGORY
-- -------------------------------------------------------
SELECT
    product_category,
    COUNT(order_id)             AS total_orders,
    ROUND(SUM(sales), 2)        AS total_revenue,
    ROUND(SUM(profit), 2)       AS total_profit,
    ROUND(AVG(discount)*100, 2) AS avg_discount_pct
FROM sales
GROUP BY product_category
ORDER BY total_revenue DESC;

-- -------------------------------------------------------
-- 4. TOP 5 BEST-SELLING PRODUCTS BY REVENUE
-- -------------------------------------------------------
SELECT
    product_name,
    SUM(quantity)               AS units_sold,
    ROUND(SUM(sales), 2)        AS total_revenue,
    ROUND(SUM(profit), 2)       AS total_profit
FROM sales
GROUP BY product_name
ORDER BY total_revenue DESC
LIMIT 5;

-- -------------------------------------------------------
-- 5. REVENUE BY REGION
-- -------------------------------------------------------
SELECT
    region,
    ROUND(SUM(sales), 2)    AS total_revenue,
    ROUND(SUM(profit), 2)   AS total_profit,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;

-- -------------------------------------------------------
-- 6. CUSTOMER SEGMENTATION BY REVENUE
-- -------------------------------------------------------
SELECT
    segment,
    COUNT(DISTINCT customer_id)     AS customer_count,
    ROUND(SUM(sales), 2)            AS total_revenue,
    ROUND(SUM(profit), 2)           AS total_profit,
    ROUND(AVG(sales), 2)            AS avg_order_value
FROM sales
GROUP BY segment
ORDER BY total_revenue DESC;

-- -------------------------------------------------------
-- 7. TOP 10 CUSTOMERS BY TOTAL SPEND
-- -------------------------------------------------------
SELECT
    customer_id,
    customer_name,
    segment,
    COUNT(order_id)             AS total_orders,
    ROUND(SUM(sales), 2)        AS total_spent,
    ROUND(SUM(profit), 2)       AS profit_generated
FROM sales
GROUP BY customer_id, customer_name, segment
ORDER BY total_spent DESC
LIMIT 10;

-- -------------------------------------------------------
-- 8. DISCOUNT IMPACT ON PROFIT (WINDOW FUNCTION)
-- -------------------------------------------------------
SELECT
    order_id,
    product_name,
    discount,
    sales,
    profit,
    ROUND(profit / sales * 100, 2)  AS profit_margin_pct,
    AVG(profit / sales * 100) OVER (PARTITION BY product_category)
        AS avg_category_margin_pct
FROM sales
ORDER BY discount DESC;

-- -------------------------------------------------------
-- 9. MONTH-OVER-MONTH REVENUE GROWTH (WINDOW FUNCTION)
-- -------------------------------------------------------
WITH monthly AS (
    SELECT
        DATE_FORMAT(order_date, '%Y-%m')    AS month,
        ROUND(SUM(sales), 2)                AS revenue
    FROM sales
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
)
SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month)     AS prev_month_revenue,
    ROUND(
        (revenue - LAG(revenue) OVER (ORDER BY month))
        / LAG(revenue) OVER (ORDER BY month) * 100, 2
    )                                       AS mom_growth_pct
FROM monthly;

-- -------------------------------------------------------
-- 10. CUMULATIVE REVENUE OVER TIME (RUNNING TOTAL)
-- -------------------------------------------------------
SELECT
    order_date,
    order_id,
    sales,
    ROUND(SUM(sales) OVER (ORDER BY order_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2)
        AS cumulative_revenue
FROM sales
ORDER BY order_date;

-- -------------------------------------------------------
-- 11. IDENTIFY HIGH-VALUE VS LOW-VALUE CUSTOMERS (CTE)
-- -------------------------------------------------------
WITH customer_revenue AS (
    SELECT
        customer_id,
        customer_name,
        segment,
        ROUND(SUM(sales), 2) AS total_spent
    FROM sales
    GROUP BY customer_id, customer_name, segment
),
percentiles AS (
    SELECT
        PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY total_spent) AS p75
    FROM customer_revenue
)
SELECT
    cr.customer_id,
    cr.customer_name,
    cr.segment,
    cr.total_spent,
    CASE
        WHEN cr.total_spent >= p.p75 THEN 'High-Value'
        ELSE 'Standard'
    END AS customer_tier
FROM customer_revenue cr, percentiles p
ORDER BY cr.total_spent DESC;
