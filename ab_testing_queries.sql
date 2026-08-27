CREATE DATABASE market_ab_testing_queries;
USE market_ab_testing_queries;
SELECT * FROM ab_test;

SELECT test_group,
COUNT(converted) AS converted_users,
ROUND((SUM(converted)/COUNT(*))*100, 2) AS conversion_rate
FROM ab_test
GROUP BY test_group;

SELECT ad_exposure,
ROUND((SUM(converted)/COUNT(*))*100, 2) AS conversion_rate
FROM ab_test
GROUP BY ad_exposure
ORDER BY conversion_rate DESC;

SELECT most_ads_day,
ROUND((SUM(converted)/COUNT(*))*100, 2) AS conversion_rate,
RANK() OVER(ORDER BY ROUND((SUM(converted)/COUNT(*))*100, 2) DESC) AS weekday_rank
FROM ab_test
GROUP BY most_ads_day;