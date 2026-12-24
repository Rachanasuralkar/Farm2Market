
-- Farm2Market: Table Creation

USE farm2market;

-- 1. Crops Table
CREATE TABLE IF NOT EXISTS crops (
    commodity_id INT PRIMARY KEY,
    crop_name VARCHAR(50) NOT NULL
);

-- 2. Markets Table
CREATE TABLE IF NOT EXISTS markets (
    market_id INT PRIMARY KEY,
    market_name VARCHAR(100) NOT NULL,
    state_id INT,
    district_id INT
);

-- 3. Market Prices Table
CREATE TABLE IF NOT EXISTS market_prices (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    price_date DATE NOT NULL,
    commodity_id INT NOT NULL,
    market_id INT NOT NULL,
    min_price DECIMAL(10,2) NOT NULL,
    max_price DECIMAL(10,2) NOT NULL,
    modal_price DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (commodity_id)
        REFERENCES crops(commodity_id),

    FOREIGN KEY (market_id)
        REFERENCES markets(market_id),

    CHECK (min_price >= 0),
    CHECK (min_price <= modal_price),
    CHECK (modal_price <= max_price)
);

-- Verify tables
SHOW TABLES;
