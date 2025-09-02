-- 1. Retrieve daily active users (DAU)
SELECT DATE(login_time) AS day, COUNT(DISTINCT user_id) AS dau
FROM user_activity
GROUP BY day;

-- 2. Feature usage breakdown
SELECT feature_used, COUNT(*) AS usage_count
FROM user_activity
GROUP BY feature_used;

-- 3. Conversion rate by experiment group
SELECT experiment_group, AVG(conversion) AS conversion_rate
FROM user_activity
GROUP BY experiment_group;

-- 4. A/B test significance (for more advanced analysis, use Python)
