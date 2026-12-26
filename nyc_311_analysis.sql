
USE nyc_311_analytics;

-- 1. Total number of records
SELECT COUNT(*) AS total_requests
FROM nyc_311_raw;

-- 2. Dataset date range
SELECT
    MIN(created_date) AS first_request_date,
    MAX(created_date) AS last_request_date
FROM nyc_311_raw;

-- 3. Check duplicate request IDs
SELECT
    unique_key,
    COUNT(*) AS duplicate_count
FROM nyc_311_raw
GROUP BY unique_key
HAVING COUNT(*) > 1;

-- 4. Check missing values
SELECT
    SUM(created_date IS NULL) AS missing_created_date,
    SUM(complaint_type IS NULL) AS missing_complaint_type,
    SUM(borough IS NULL) AS missing_borough,
    SUM(status IS NULL) AS missing_status
FROM nyc_311_raw;

-- 5. Complaint type distribution
SELECT
    complaint_type,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY complaint_type
ORDER BY total_requests DESC;

-- 6. Borough-wise request distribution
SELECT
    borough,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY borough
ORDER BY total_requests DESC;

-- 7. Request status distribution
SELECT
    status,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY status
ORDER BY total_requests DESC;

-- 8. Agency-wise request distribution
SELECT
    agency,
    agency_name,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY agency, agency_name
ORDER BY total_requests DESC;

-- 9. Top 10 complaint descriptors
SELECT
    descriptor,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY descriptor
ORDER BY total_requests DESC
LIMIT 10;

-- 10. Borough-wise complaint analysis
SELECT
    borough,
    complaint_type,
    COUNT(*) AS total_requests
FROM nyc_311_raw
GROUP BY borough, complaint_type
ORDER BY borough, total_requests DESC;

-- 11. Average request resolution time in minutes
SELECT
    ROUND(AVG(
        TIMESTAMPDIFF(
            MINUTE,
            STR_TO_DATE(created_date, '%Y-%m-%dT%H:%i:%s.%f'),
            STR_TO_DATE(closed_date, '%Y-%m-%dT%H:%i:%s.%f')
        )
    ), 2) AS avg_resolution_minutes
FROM nyc_311_raw
WHERE closed_date IS NOT NULL
  AND closed_date <> '';
