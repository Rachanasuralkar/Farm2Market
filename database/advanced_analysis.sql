
-- Farm2Market: Advanced SQL Analysis

USE farm2market;

-- Q1. Average modal price of each crop
-- across different markets

SELECT
    c.crop_name,
    m.market_name,
    COUNT(*) AS total_records,
    ROUND(AVG(mp.modal_price), 2)
        AS avg_modal_price
FROM market_prices mp
JOIN crops c
    ON mp.commodity_id = c.commodity_id
JOIN markets m
    ON mp.market_id = m.market_id
GROUP BY
    c.crop_name,
    m.market_name
ORDER BY
    c.crop_name,
    avg_modal_price DESC;





-- Q2. Top market for each crop
-- Using ROW_NUMBER() window function

WITH market_ranking AS (
    SELECT
        c.crop_name,
        m.market_name,
        COUNT(*) AS total_records,
        ROUND(AVG(mp.modal_price), 2)
            AS avg_modal_price,

        ROW_NUMBER() OVER (
            PARTITION BY c.crop_name
            ORDER BY AVG(mp.modal_price) DESC
        ) AS market_rank

    FROM market_prices mp

    JOIN crops c
        ON mp.commodity_id = c.commodity_id

    JOIN markets m
        ON mp.market_id = m.market_id

    GROUP BY
        c.crop_name,
        m.market_name
)

SELECT
    crop_name,
    market_name,
    total_records,
    avg_modal_price
FROM market_ranking
WHERE market_rank = 1
ORDER BY avg_modal_price DESC;





-- Q3. Monthly average modal price
-- for each crop

SELECT
    c.crop_name,
    YEAR(mp.price_date) AS price_year,
    MONTH(mp.price_date) AS price_month,
    ROUND(AVG(mp.modal_price), 2)
        AS monthly_avg_price,
    COUNT(*) AS total_records

FROM market_prices mp

JOIN crops c
    ON mp.commodity_id = c.commodity_id

GROUP BY
    c.crop_name,
    YEAR(mp.price_date),
    MONTH(mp.price_date)

ORDER BY
    c.crop_name,
    price_year,
    price_month;




-- Q4. Calculate month-over-month price changes
-- Using the LAG() window function

WITH monthly_prices AS (
    SELECT
        c.commodity_id,
        c.crop_name,
        YEAR(mp.price_date) AS price_year,
        MONTH(mp.price_date) AS price_month,

        ROUND(AVG(mp.modal_price), 2)
            AS monthly_avg_price

    FROM market_prices mp

    JOIN crops c
        ON mp.commodity_id = c.commodity_id

    GROUP BY
        c.commodity_id,
        c.crop_name,
        YEAR(mp.price_date),
        MONTH(mp.price_date)
),

price_comparison AS (
    SELECT
        crop_name,
        price_year,
        price_month,
        monthly_avg_price,

        LAG(monthly_avg_price) OVER (
            PARTITION BY commodity_id
            ORDER BY price_year, price_month
        ) AS previous_month_price

    FROM monthly_prices
)

SELECT
    crop_name,
    price_year,
    price_month,
    monthly_avg_price,
    previous_month_price,

    ROUND(
        monthly_avg_price - previous_month_price, 2
    ) AS price_change,

    ROUND(
        (monthly_avg_price - previous_month_price)
        / NULLIF(previous_month_price, 0) * 100,
        2
    ) AS percentage_change

FROM price_comparison

ORDER BY crop_name, price_year, price_month;








-- Q5: Calculate crop-wise price volatility

SELECT
    c.crop_name,
    COUNT(*) AS total_records,
    ROUND(AVG(mp.modal_price), 2) AS average_price,
    ROUND(STDDEV_POP(mp.modal_price), 2) AS price_std_deviation,
    ROUND(
        STDDEV_POP(mp.modal_price) / NULLIF(AVG(mp.modal_price), 0) * 100,
        2
    ) AS coefficient_of_variation
FROM market_prices mp
JOIN crops c
    ON mp.commodity_id = c.commodity_id
GROUP BY c.crop_name
ORDER BY coefficient_of_variation DESC;



-- Q6: Top 3 markets with lowest average price for each crop

WITH market_comparison AS (
    SELECT
        c.crop_name,
        m.market_name,
        COUNT(*) AS total_records,
        ROUND(AVG(mp.modal_price), 2) AS average_modal_price,
        ROUND(MIN(mp.modal_price), 2) AS minimum_price,
        ROUND(MAX(mp.modal_price), 2) AS maximum_price
    FROM market_prices mp
    JOIN crops c
        ON mp.commodity_id = c.commodity_id
    JOIN markets m
        ON mp.market_id = m.market_id
    GROUP BY c.crop_name, m.market_name
    HAVING COUNT(*) >= 5
),
market_ranking AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY crop_name
            ORDER BY average_modal_price ASC
        ) AS market_rank
    FROM market_comparison
)
SELECT
    crop_name,
    market_name,
    total_records,
    average_modal_price,
    minimum_price,
    maximum_price,
    market_rank
FROM market_ranking
WHERE market_rank <= 3
ORDER BY crop_name, market_rank;

-- Q7: Price difference between highest and lowest average-price markets

WITH market_prices_summary AS (
    SELECT
        c.crop_name,
        m.market_name,
        COUNT(*) AS total_records,
        AVG(mp.modal_price) AS average_price
    FROM market_prices mp
    JOIN crops c
        ON mp.commodity_id = c.commodity_id
    JOIN markets m
        ON mp.market_id = m.market_id
    GROUP BY c.crop_name, m.market_name
    HAVING COUNT(*) >= 5
),
crop_price_comparison AS (
    SELECT
        crop_name,
        market_name,
        total_records,
        average_price,
        FIRST_VALUE(market_name) OVER (
            PARTITION BY crop_name
            ORDER BY average_price ASC
        ) AS lowest_price_market,
        FIRST_VALUE(average_price) OVER (
            PARTITION BY crop_name
            ORDER BY average_price ASC
        ) AS lowest_average_price,
        FIRST_VALUE(market_name) OVER (
            PARTITION BY crop_name
            ORDER BY average_price DESC
        ) AS highest_price_market,
        FIRST_VALUE(average_price) OVER (
            PARTITION BY crop_name
            ORDER BY average_price DESC
        ) AS highest_average_price
    FROM market_prices_summary
)
SELECT DISTINCT
    crop_name,
    lowest_price_market,
    ROUND(lowest_average_price, 2) AS lowest_average_price,
    highest_price_market,
    ROUND(highest_average_price, 2) AS highest_average_price,
    ROUND(highest_average_price - lowest_average_price, 2)
        AS price_difference
FROM crop_price_comparison
ORDER BY crop_name;

-- Q8: Monthly price trends for each crop and market

SELECT
    c.crop_name,
    m.market_name,
    YEAR(mp.price_date) AS price_year,
    MONTH(mp.price_date) AS price_month,
    COUNT(*) AS total_records,
    ROUND(AVG(mp.modal_price), 2) AS monthly_avg_price,
    ROUND(MIN(mp.modal_price), 2) AS minimum_price,
    ROUND(MAX(mp.modal_price), 2) AS maximum_price
FROM market_prices mp
JOIN crops c
    ON mp.commodity_id = c.commodity_id
JOIN markets m
    ON mp.market_id = m.market_id
GROUP BY
    c.crop_name,
    m.market_name,
    YEAR(mp.price_date),
    MONTH(mp.price_date)
ORDER BY
    c.crop_name,
    m.market_name,
    price_year,
    price_month;



-- Q9: Daily price changes for each crop and market

WITH daily_prices AS (
    SELECT
        c.commodity_id,
        c.crop_name,
        m.market_name,
        mp.price_date,
        ROUND(AVG(mp.modal_price), 2) AS daily_avg_price
    FROM market_prices mp
    JOIN crops c
        ON mp.commodity_id = c.commodity_id
    JOIN markets m
        ON mp.market_id = m.market_id
    GROUP BY
        c.commodity_id,
        c.crop_name,
        m.market_name,
        mp.price_date
),
price_changes AS (
    SELECT
        crop_name,
        market_name,
        price_date,
        daily_avg_price,
        LAG(daily_avg_price) OVER (
            PARTITION BY commodity_id, market_name
            ORDER BY price_date
        ) AS previous_price
    FROM daily_prices
)
SELECT
    crop_name,
    market_name,
    price_date,
    daily_avg_price,
    previous_price,
    ROUND(daily_avg_price - previous_price, 2) AS price_change,
    ROUND(
        (daily_avg_price - previous_price)
        / NULLIF(previous_price, 0) * 100,
        2
    ) AS percentage_change
FROM price_changes
ORDER BY crop_name, market_name, price_date;


-- Q10: Highest and lowest recorded prices for each crop

SELECT
    c.crop_name,
    COUNT(*) AS total_records,
    ROUND(MIN(mp.modal_price), 2) AS lowest_recorded_price,
    ROUND(MAX(mp.modal_price), 2) AS highest_recorded_price,
    ROUND(AVG(mp.modal_price), 2) AS average_price,
    ROUND(
        MAX(mp.modal_price) - MIN(mp.modal_price), 2
    ) AS price_range
FROM market_prices mp
JOIN crops c
    ON mp.commodity_id = c.commodity_id
GROUP BY c.crop_name
ORDER BY price_range DESC;