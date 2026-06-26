-- ============================================================
-- DAY 5 — SQL BASICS (WITH HINTS)
-- Fill in each section. Use SQLTools → Run Selected Query.
-- ============================================================


-- ============================================================
-- 1️⃣ CREATE TABLE (Run this EXACT block)
-- ============================================================

CREATE TABLE IF NOT EXISTS athlete_loads (
    athlete_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    week INTEGER,
    load INTEGER,
    rpe REAL
);


-- ============================================================
-- 2️⃣ INSERT DATA (Run once)
-- ============================================================

INSERT INTO athlete_loads (name, week, load, rpe)
VALUES
('Ava', 1, 2100, 5.2),
('Noah', 1, 1800, 6.0),
('Zach', 1, 2600, 7.3),
('Liam', 1, 1950, 5.7),
('Julian', 1, 4200, 8.1); 


-- ============================================================
-- 3️⃣ SELECT ALL DATA
-- Task: Select all rows, all columns.
-- Hint: SELECT * FROM table_name;
-- ============================================================

-- ✏️ YOUR CODE HERE:

SELECT * FROM athlete_loads;


-- ============================================================
-- 4️⃣ SELECT SPECIFIC COLUMNS
-- Task: Return only the athlete's name and load.
-- Hint: SELECT col1, col2 FROM table;
-- ============================================================

-- ✏️ YOUR CODE HERE:


SELECT name, load FROM athlete_loads;

-- ============================================================
-- 5️⃣ FILTER — Loads Above 2000
-- Task: Only show rows where load is greater than 2000.
-- Hint: WHERE load > 2000
-- ============================================================

-- ✏️ YOUR CODE HERE:

SELECT * FROM athlete_loads
WHERE load > 2000;


-- ============================================================
-- 6️⃣ SORT — Highest Load First
-- Task: Sort athletes by load in descending order.
-- Hint: ORDER BY load DESC
-- ============================================================

-- ✏️ YOUR CODE HERE:

SELECT * FROM athlete_loads
ORDER BY load DESC;


-- ============================================================
-- 7️⃣ COMBINING CONDITIONS (AND)
-- Task: Show athletes with load > 2000 AND RPE > 6
-- Hint: WHERE load > 2000 AND rpe > 6
-- ============================================================

-- ✏️ YOUR CODE HERE:

SELECT * FROM athlete_loads
WHERE load > 2000 AND rpe > 6;


-- ============================================================
-- 8️⃣ CALCULATED COLUMN — session_load
-- Task: Calculate load * rpe and name it "session_load".
-- Hint: load * rpe AS session_load
-- ============================================================

-- ✏️ YOUR CODE HERE:

SELECT name, load, rpe, (load * rpe) AS session_load
FROM athlete_loads;


-- ============================================================
-- 9️⃣ AGGREGATION — Team Average Load
-- Task: Calculate the average load of all athletes.
-- Hint: SELECT AVG(load) FROM table
-- ============================================================

-- ✏️ YOUR CODE HERE:


SELECT AVG (load) AS average_load
FROM athlete_loads;

-- ============================================================
-- 🔟 GROUPING — Average Load by Week
-- Task: Group results by week and calculate average per week.
-- Hint: SELECT week, AVG(load) FROM table GROUP BY week
-- ============================================================

-- ✏️ YOUR CODE HERE:


SELECT week, AVG(load) AS average_load
FROM athlete_loads
GROUP BY week;

-- ============================================================
-- 1️⃣1️⃣ CHALLENGE (Optional)
-- Task A: Insert Week 2 loads for all athletes.
-- Hint: INSERT INTO table (columns) VALUES (...);
--
-- Task B: Re-run your GROUP BY week query to compare Week 1 vs Week 2.
-- ============================================================

-- ✏️ YOUR CODE HERE:
INSERT INTO athlete_loads (name, week, load, rpe)
VALUES
('Ava', 2, 2300, 5.8),
('Noah', 2, 1900, 6.1),
('Zach', 2, 2800, 7.5),
('Liam', 2, 2000, 5.9),
('Julian', 2, 4400, 8.3);

SELECT week, AVG(load) AS average_load
FROM athlete_loads
GROUP BY week;


-- ============================================================
-- Reflection (Write in comments)
-- 1. Which SQL function do you understand best now?
-- 2. Which part of SQL filtering is still confusing?
-- 3. How could SQL help you track weekly workloads?
-- ============================================================
# 1. I understand the SELECT and WHERE Functions the best now
# 2. I am still lost on using GROUP BY, AS, VALUES, AND INSERT INTO
# 3. SQL could help me track weekly workloads by allowing me to organize and filter data

