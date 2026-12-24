
-- Farm2Market: Insert Master Data

USE farm2market;

-- Insert Crop Records
INSERT IGNORE INTO crops
(commodity_id, crop_name)
VALUES
(1, 'Wheat'),
(13, 'Soyabean'),
(15, 'Cotton'),
(23, 'Onion'),
(24, 'Potato'),
(78, 'Tomato');

-- Insert Pune Market Records
INSERT IGNORE INTO markets
(market_id, market_name, state_id, district_id)
VALUES
(3110, 'Pune(Hadapsar)', 27, 521),
(577, 'Manchar', 27, 521),
(2495, 'Pune(Khadiki)', 27, 521),
(1456, 'Nira', 27, 521),
(576, 'Baramati', 27, 521),
(1827, 'Shirur', 27, 521),
(2492, 'Junnar(Otur)', 27, 521),
(3960, 'Junnar(Narayangaon)', 27, 521),
(2385, 'Mulshi', 27, 521),
(172, 'Pune', 27, 521),
(1454, 'Dound', 27, 521),
(2493, 'Khed(Chakan)', 27, 521),
(4752, 'Pune(Moshi)', 27, 521),
(4751, 'Pune(Manjri)', 27, 521),
(2494, 'Pune(Pimpri)', 27, 521),
(173, 'Khed', 27, 521),
(3958, 'Junnar(Alephata)', 27, 521),
(1455, 'Junnar', 27, 521),
(1171, 'Indapur', 27, 521);

-- Verify inserted records
SELECT COUNT(*) AS total_crops FROM crops;

SELECT COUNT(*) AS total_markets FROM markets;
