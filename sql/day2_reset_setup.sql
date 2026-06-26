-- day2_reset_setup.sql

-- ============================================================
-- DAY 2 — RESET & SETUP (SQL)
-- Goal:
-- 1) Refresh basic SQL structure
-- 2) Practice SELECT, WHERE, ORDER BY, and GROUP BY
-- 3) Query a small training_loads table
-- 4) Write 5 base queries
--
-- Instructions:
-- - Work from top to bottom
-- - Fill in every spot that says: YOUR CODE HERE
-- - Read the comments before each section
-- - Try first, then use the hint
-- - Do not skip to the bottom
-- ============================================================



-- ============================================================
-- SECTION 0 — HOW TO USE THIS FILE
-- ============================================================
-- You can run this in:
-- - SQLite
-- - DB Browser for SQLite
-- - VS Code SQL extension
--
-- If you already have athlete_data.db or another practice database,
-- you can use that.
--
-- If not, this file gives you a tiny table to practice with.
-- First run the CREATE TABLE and INSERT statements below.
-- Then start writing the queries.
-- ============================================================



-- ============================================================
-- SECTION 1 — CREATE A PRACTICE TABLE
-- ============================================================
-- TASK:
-- Create a table called training_loads
--
-- It should have these columns:
-- athlete_name        TEXT
-- team                TEXT
-- session_type        TEXT
-- duration_min        INTEGER
-- player_load         REAL
-- date                TEXT
--
-- HINT:
-- CREATE TABLE table_name (
--     column_name data_type,
--     ...
-- );
-- ============================================================


DROP TABLE IF EXISTS training_loads;

CREATE TABLE training_loads (
    athlete_name TEXT,
    team TEXT,
    session_type TEXT,
    duration_min INTEGER,
    player_load REAL,
    date TEXT
);

-- ============================================================
-- SECTION 2 — INSERT PRACTICE DATA
-- ============================================================
-- TASK:
-- Insert the rows below into training_loads
--
-- This gives you enough data to practice:
-- - SELECT
-- - WHERE
-- - ORDER BY
-- - GROUP BY
--
-- Do not overthink this part.
-- Just get the table loaded first.
-- ============================================================

INSERT INTO training_loads (
    athlete_name,
    team,
    session_type,
    duration_min,
    player_load,
    date
)
VALUES
    ('Edson Mhlanga', 'First Team', 'Training', 75, 520, '2026-04-20'),
    ('Chris Young', 'First Team', 'Training', 80, 610, '2026-04-20'),
    ('Marcus Reed', 'First Team', 'Lift', 45, 210, '2026-04-20'),
    ('Edson Mhlanga', 'First Team', 'Match', 90, 780, '2026-04-22'),
    ('Chris Young', 'First Team', 'Match', 90, 830, '2026-04-22'),
    ('Marcus Reed', 'First Team', 'Training', 70, 490, '2026-04-22'),
    ('Jalen Price', 'Academy', 'Training', 65, 430, '2026-04-21'),
    ('Jalen Price', 'Academy', 'Match', 85, 690, '2026-04-23'),
    ('Andre Lewis', 'Academy', 'Lift', 50, 240, '2026-04-21'),
    ('Andre Lewis', 'Academy', 'Training', 60, 410, '2026-04-23');

SELECT * FROM training_loads; -- Check that the data looks right

-- ============================================================
-- SECTION 3 — LOOK AT THE WHOLE TABLE
-- ============================================================
-- TASK:
-- Write a query that returns all columns and all rows
-- from training_loads.
--
-- HINT:
-- SELECT ... FROM ...
-- ============================================================

-- YOUR CODE HERE

SELECT * FROM training_loads;


-- ============================================================
-- SECTION 4 — SELECT SPECIFIC COLUMNS
-- ============================================================
-- TASK:
-- Return only:
-- athlete_name
-- session_type
-- player_load
--
-- HINT:
-- You do not always need SELECT *
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, session_type, player_load FROM training_loads;

-- ============================================================
-- SECTION 5 — FILTER WITH WHERE
-- ============================================================
-- TASK:
-- Return only rows where session_type is 'Match'
--
-- HINT:
-- WHERE column_name = 'value'
-- ============================================================

-- YOUR CODE HERE

SELECT * FROM training_loads
WHERE session_type = 'Match';


-- ============================================================
-- SECTION 6 — FILTER FOR ONE ATHLETE
-- ============================================================
-- TASK:
-- Return all rows for Edson Mhlanga only
--
-- HINT:
-- Use WHERE on athlete_name
-- ============================================================

--  YOUR CODE HERE

SELECT * FROM training_loads
WHERE athlete_name = 'Edson Mhlanga';


-- ============================================================
-- SECTION 7 — FILTER WITH A NUMBER CONDITION
-- ============================================================
-- TASK:
-- Return rows where player_load is greater than 500
--
-- HINT:
-- WHERE player_load > ...
-- ============================================================

--  YOUR CODE HERE
SELECT * FROM training_loads
WHERE  player_load > 500;


-- ============================================================
-- SECTION 8 — SORT RESULTS
-- ============================================================
-- TASK:
-- Return all rows ordered by player_load from highest to lowest
--
-- HINT:
-- ORDER BY column_name DESC
-- ============================================================

--  YOUR CODE HERE

SELECT * FROM training_loads
ORDER BY player_load DESC;

-- ============================================================
-- SECTION 9 — SORT RESULTS THE OTHER WAY
-- ============================================================
-- TASK:
-- Return all rows ordered by date from earliest to latest
--
-- HINT:
-- ORDER BY column_name ASC
--
-- Note:
-- ASC is optional in many SQL systems, but write it anyway
-- so you get used to it.
-- ============================================================

--  YOUR CODE HERE

SELECT * FROM training_loads
ORDER BY date ASC;

-- ============================================================
-- SECTION 10 — GROUP BY TEAM
-- ============================================================
-- TASK:
-- Find the average player_load for each team
--
-- Return:
-- team
-- average_player_load
--
-- HINT 1:
-- Use AVG(player_load)
--
-- HINT 2:
-- If you are summarizing by team, you need GROUP BY team
-- ============================================================

--  YOUR CODE HERE
 SELECT team, AVG(player_load) AS average_player_load, 
    FROM training_loads
    GROUP BY team;

--Rounded to two decimal places:
SELECT team, round(AVG(player_load), 2) AS average_player_load
    FROM training_loads
    GROUP BY team;
-- ============================================================
-- SECTION 11 — GROUP BY SESSION TYPE
-- ============================================================
-- TASK:
-- Find the average duration_min for each session_type
--
-- Return:
-- session_type
-- average_duration
--
-- HINT:
-- AVG(duration_min)
-- GROUP BY ...
-- ============================================================

-- YOUR CODE HERE

SELECT session_type, AVG(duration_min) AS average_duration
FROM training_loads
GROUP BY session_type;

--Rounded to two decimal places:
SELECT session_type, round(AVG(duration_min), 2) AS average_duration
FROM training_loads
GROUP BY session_type;


-- ============================================================
-- SECTION 12 — COUNT ROWS BY SESSION TYPE
-- ============================================================
-- TASK:
-- Count how many rows exist for each session_type
--
-- Return:
-- session_type
-- session_count
--
-- HINT:
-- COUNT(*)
-- ============================================================

-- YOUR CODE HERE

SELECT session_type, COUNT(*) AS session_count
FROM training_loads
GROUP BY session_type;

-- ============================================================
-- SECTION 13 — COMBINE WHERE + ORDER BY
-- ============================================================
-- TASK:
-- Return only Training sessions
-- Then sort them by player_load from highest to lowest
--
-- This is important because real queries often combine steps.
-- ============================================================

--  YOUR CODE HERE

SELECT * FROM training_loads
WHERE session_type = 'Training'
ORDER BY player_load DESC;

-- ============================================================
-- SECTION 14 — COMBINE WHERE + GROUP BY
-- ============================================================
-- TASK:
-- For the First Team only,
-- calculate the average player_load by session_type
--
-- Return:
-- session_type
-- average_player_load
--
-- HINT:
-- First filter the rows
-- Then group the remaining rows
-- ============================================================

-- YOUR CODE HERE

SELECT session_type, AVG(player_load) as average_player_load
FROM training_loads
WHERE team = 'First Team'
GROUP BY session_type;

-- ============================================================
-- SECTION 15 — WRITE YOUR 5 BASE QUERIES
-- ============================================================
-- This is the main goal of the day.
--
-- Write 5 clean base queries using the table.
--
-- They should cover:
-- 1) SELECT all
-- 2) SELECT specific columns
-- 3) WHERE
-- 4) ORDER BY
-- 5) GROUP BY
--
-- You may reuse ideas from above,
-- but write them cleanly on your own below.
-- ============================================================


-- QUERY 1
--  YOUR CODE HERE

SELECT athlete_name, player_load
FROM training_loads
WHERE team = 'First Team'
ORDER BY player_load DESC;


-- QUERY 2
-- YOUR CODE HERE

SELECT session_type, COUNT(*) AS session_count
FROM training_loads
WHERE team = 'Academy'
GROUP BY session_type

-- QUERY 3
-- YOUR CODE HERE

SELECT athlete_name, player_load
FROM training_loads
WHERE player_load > 200
AND session_type = 'Lift'
ORDER BY player_load DESC;

-- QUERY 4
-- YOUR CODE HERE

SELECT athlete_name, date, player_load
FROM training_loads
WHERE date >= '2026-04-22'
ORDER BY date ASC, player_load DESC;

-- QUERY 5
--  YOUR CODE HERE

SELECT athlete_name, SUM(player_load) AS total_player_load
FROM training_loads
WHERE duration_min >= 60
and date < '2026-04-22'
GROUP BY athlete_name;



-- ============================================================
-- SECTION 16 — THINKING QUESTIONS
-- ============================================================
-- Answer these in comments:
--
-- 1) What does SELECT do?
-- 2) What does WHERE do?
-- 3) What does ORDER BY do?
-- 4) What does GROUP BY do?
-- 5) When would GROUP BY be useful in sport science data?
--
-- Example:
-- -- 1) SELECT ...
-- ============================================================

--  YOUR CODE HERE

-- 1) SELECT specifies which columns to return and can also be used to calculate new values (like averages or sums).
-- 2) WHERE filters the rows based on specified conditions, allowing you to focus on specific subsets of data.
-- 3) ORDER BY sorts the results based on one or more columns, either in ascending (ASC) or descending (DESC) order.
-- 4) GROUP BY groups rows that have the same values in specified columns into summary rows, often used with aggregate functions like COUNT, AVG, SUM, etc.
-- 5) GROUP BY would be useful in sport science data when you want to summarize data by categories, such as calculating average player load by team, session type



-- ============================================================
-- SECTION 17 — OPTIONAL CHALLENGE
-- ============================================================
-- Only do this after the rest is working.
--
-- TASK:
-- Find the total player_load for each athlete_name
--
-- Return:
-- athlete_name
-- total_player_load
--
-- Then sort from highest to lowest total_player_load
--
-- HINT:
-- SUM(...)
-- GROUP BY ...
-- ORDER BY ...
-- ============================================================

--  YOUR CODE HERE

SELECT athlete_name, SUM(player_load) as total_player_load
FROM training_loads
GROUP BY athlete_name
ORDER BY total_player_load DESC;




-- ============================================================
-- END OF DAY 2 CHECKLIST
-- ============================================================
-- You are done when:
-- [ ] The table is created
-- [ ] The rows are inserted
-- [ ] You can query all rows
-- [ ] You can filter rows with WHERE
-- [ ] You can sort rows with ORDER BY
-- [ ] You can summarize rows with GROUP BY
-- [ ] You wrote 5 base queries on your own
--
-- When you finish, send me:
-- 1) your filled-in SQL
-- or
-- 2) the first query that breaks
-- and I’ll help you fix it step by step.
-- ============================================================

--CODE ALL IN ONE
DROP TABLE IF EXISTS training_loads;

CREATE TABLE training_loads (
    athlete_name TEXT,
    team TEXT,
    session_type TEXT,
    duration_min INTEGER,
    player_load REAL,
    date TEXT
);

INSERT INTO training_loads (
    athlete_name,
    team,
    session_type,
    duration_min,
    player_load,
    date
)
VALUES
    ('Edson Mhlanga', 'First Team', 'Training', 75, 520, '2026-04-20'),
    ('Chris Young', 'First Team', 'Training', 80, 610, '2026-04-20'),
    ('Marcus Reed', 'First Team', 'Lift', 45, 210, '2026-04-20'),
    ('Edson Mhlanga', 'First Team', 'Match', 90, 780, '2026-04-22'),
    ('Chris Young', 'First Team', 'Match', 90, 830, '2026-04-22'),
    ('Marcus Reed', 'First Team', 'Training', 70, 490, '2026-04-22'),
    ('Jalen Price', 'Academy', 'Training', 65, 430, '2026-04-21'),
    ('Jalen Price', 'Academy', 'Match', 85, 690, '2026-04-23'),
    ('Andre Lewis', 'Academy', 'Lift', 50, 240, '2026-04-21'),
    ('Andre Lewis', 'Academy', 'Training', 60, 410, '2026-04-23');

SELECT * FROM training_loads;

SELECT * FROM training_loads;

SELECT athlete_name, session_type, player_load FROM training_loads;

SELECT * FROM training_loads
WHERE session_type = 'Match';

SELECT * FROM training_loads
WHERE athlete_name = 'Edson Mhlanga';

SELECT * FROM training_loads
WHERE  player_load > 500;

SELECT * FROM training_loads
ORDER BY player_load DESC;

SELECT * FROM training_loads
ORDER BY date ASC;

SELECT team, AVG(player_load) AS average_player_load, 
    FROM training_loads
    GROUP BY team;

SELECT team, round(AVG(player_load), 2) AS average_player_load
    FROM training_loads
    GROUP BY team;

SELECT session_type, AVG(duration_min) AS average_duration
FROM training_loads
GROUP BY session_type;

SELECT session_type, round(AVG(duration_min), 2) AS average_duration
FROM training_loads
GROUP BY session_type;

SELECT session_type, COUNT(*) AS session_count
FROM training_loads
GROUP BY session_type;

SELECT * FROM training_loads
WHERE session_type = 'Training'
ORDER BY player_load DESC;

SELECT session_type, AVG(player_load) as average_player_load
FROM training_loads
WHERE team = 'First Team'
GROUP BY session_type;

SELECT athlete_name, player_load
FROM training_loads
WHERE team = 'First Team'
ORDER BY player_load DESC;

SELECT session_type, COUNT(*) AS session_count
FROM training_loads
WHERE team = 'Academy'
GROUP BY session_type

SELECT athlete_name, player_load
FROM training_loads
WHERE player_load > 200
AND session_type = 'Lift'
ORDER BY player_load DESC;

SELECT athlete_name, date, player_load
FROM training_loads
WHERE date >= '2026-04-22'
ORDER BY date ASC, player_load DESC;

SELECT athlete_name, SUM(player_load) AS total_player_load
FROM training_loads
WHERE duration_min >= 60
and date < '2026-04-22'
GROUP BY athlete_name;

SELECT athlete_name, SUM(player_load) as total_player_load
FROM training_loads
GROUP BY athlete_name
ORDER BY total_player_load DESC;
