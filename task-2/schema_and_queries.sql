CREATE TABLE Users(
    user_id INT PRIMARY KEY,
    name varchar(50),
    email varchar(100),
    age INT,
    country varchar(50)
);

CREATE TABLE Events(
    event_id INT PRIMARY KEY,
    event_name varchar(50),
    category varchar(50),
    event_date date
);

CREATE TABLE ActivityLogs(
     log_id INT PRIMARY KEY,
    user_id INT,
    event_id INT,
    activity_type VARCHAR(50),
    timestamp DATETIME,
    duration INT,
    FOREIGN KEY (user_id) REFERENCES Users(user_id),
    FOREIGN KEY (event_id) REFERENCES Events(event_id)

);

-- Q1
SELECT u.name, u.email, a.activity_type, a.timestamp
FROM Users u
JOIN ActivityLogs a ON u.user_id = a.user_id;

-- Q2
SELECT u.name, e.event_name, a.duration
FROM ActivityLogs a
JOIN Users u ON a.user_id = u.user_id
JOIN Events e ON a.event_id = e.event_id;

--Q3
SELECT e.category, COUNT(*) AS total_logs
FROM ActivityLogs a
JOIN Events e ON a.event_id = e.event_id
GROUP BY e.category;

--Q4
SELECT name, age
FROM Users
WHERE age > (
    SELECT AVG(age)
    FROM Users
);

--Q5
SELECT name,
       age,
       CASE 
           WHEN age < 25 THEN 'Young'
           WHEN age BETWEEN 25 AND 40 THEN 'Adult'
           ELSE 'Senior'
       END AS age_group
FROM Users;

--Q6
SELECT 
    user_id,
    duration,
    AVG(duration) OVER (PARTITION BY user_id) AS avg_user_duration
FROM ActivityLogs;

--Q7
SELECT *
FROM ActivityLogs
ORDER BY duration DESC
LIMIT 3;

--Q8
SELECT u.user_id, u.name
FROM Users u
LEFT JOIN ActivityLogs a ON u.user_id = a.user_id
WHERE a.user_id IS NULL;

