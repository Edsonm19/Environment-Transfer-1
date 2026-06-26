-- day5_case_when_grouped_summaries.sql

-- ============================================================
-- DAY 5 — REFRESH CORE WORKFLOW (SQL)
-- Topic:
-- CASE WHEN, aliases, and grouped summaries
--
-- Goal:
-- Create a session load summary by day type and athlete.
--
-- Instructions:
-- - Work from top to bottom
-- - Fill in every spot that says: YOUR CODE HERE
-- - Do not skip ahead
-- - Try the section first, then read the hint
-- - Send me the first query that breaks
-- ============================================================



-- ============================================================
-- SECTION 1 — CREATE PRACTICE TABLE
-- ============================================================
-- This part is setup.
-- Run it first.
-- ============================================================

DROP TABLE IF EXISTS session_loads;

CREATE TABLE session_loads (
    athlete_name TEXT,
    team TEXT,
    date TEXT,
    session_type TEXT,
    day_type TEXT,
    duration_min INTEGER,
    player_load REAL,
    total_distance_m REAL,
    hsr_m REAL
);



-- ============================================================
-- SECTION 2 — INSERT PRACTICE DATA
-- ============================================================
-- This part is also setup.
-- Run it after creating the table.
-- ============================================================

INSERT INTO session_loads (
    athlete_name,
    team,
    date,
    session_type,
    day_type,
    duration_min,
    player_load,
    total_distance_m,
    hsr_m
)
VALUES
    ('Edson Mhlanga', 'First Team', '2026-04-20', 'Training', 'MD-3', 75, 520, 6200, 420),
    ('Edson Mhlanga', 'First Team', '2026-04-21', 'Training', 'MD-2', 65, 460, 5400, 310),
    ('Edson Mhlanga', 'First Team', '2026-04-22', 'Training', 'MD-1', 45, 280, 3400, 140),
    ('Edson Mhlanga', 'First Team', '2026-04-23', 'Match', 'MD', 90, 780, 9800, 760),

    ('Chris Young', 'First Team', '2026-04-20', 'Training', 'MD-3', 80, 610, 6900, 500),
    ('Chris Young', 'First Team', '2026-04-21', 'Training', 'MD-2', 70, 500, 5900, 360),
    ('Chris Young', 'First Team', '2026-04-22', 'Training', 'MD-1', 40, 250, 3100, 110),
    ('Chris Young', 'First Team', '2026-04-23', 'Match', 'MD', 90, 830, 10100, 820),

    ('Marcus Reed', 'First Team', '2026-04-20', 'Training', 'MD-3', 70, 490, 5800, 390),
    ('Marcus Reed', 'First Team', '2026-04-21', 'Training', 'MD-2', 60, 430, 5100, 290),
    ('Marcus Reed', 'First Team', '2026-04-22', 'Lift', 'MD-1', 45, 210, 1200, 0),
    ('Marcus Reed', 'First Team', '2026-04-23', 'Match', 'MD', 72, 690, 8200, 610),

    ('Jalen Price', 'Academy', '2026-04-20', 'Training', 'MD-3', 65, 430, 5200, 280),
    ('Jalen Price', 'Academy', '2026-04-21', 'Training', 'MD-2', 55, 360, 4400, 220),
    ('Jalen Price', 'Academy', '2026-04-22', 'Training', 'MD-1', 35, 190, 2600, 80),
    ('Jalen Price', 'Academy', '2026-04-23', 'Match', 'MD', 85, 690, 9100, 700);



-- ============================================================
-- SECTION 3 — CHECK THE TABLE
-- ============================================================
-- TASK:
-- Return the entire table.
--
-- You should see 16 rows.
--
-- MEDIUM HINT:
-- This is the simplest query you can write.
-- You are not filtering, grouping, or calculating anything yet.
-- ============================================================

-- YOUR CODE HERE


SELECT * FROM session_loads;

-- ============================================================
-- SECTION 4 — SELECT ONLY THE COLUMNS YOU NEED
-- ============================================================
-- TASK:
-- Return only:
-- athlete_name
-- date
-- day_type
-- player_load
--
-- MEDIUM HINT:
-- Instead of asking SQL for every column, choose only the columns
-- that matter for this question.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, date, day_type, player_load FROM session_loads;




-- ============================================================
-- SECTION 5 — ALIASES
-- ============================================================
-- TASK:
-- Return these columns:
-- athlete_name
-- player_load
-- total_distance_m
--
-- But make the output column names cleaner:
-- athlete
-- load
-- distance
--
-- MEDIUM HINT:
-- The original column names stay the same in the table.
-- You are only changing how they appear in the result.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name AS athlete, player_load AS load, total_distance_m AS distance FROM session_loads;

-- ============================================================
-- SECTION 6 — CALCULATED COLUMN
-- ============================================================
-- TASK:
-- Create player load per minute.
--
-- Return:
-- athlete_name
-- day_type
-- player_load
-- duration_min
-- player_load_per_min
--
-- Formula:
-- player_load divided by duration_min
--
-- MEDIUM HINT:
-- SQL can do math inside the SELECT section.
-- The new calculated value should have a readable name.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type, player_load, 
duration_min, player_load / duration_min AS player_load_per_min 
FROM session_loads;
-- ============================================================
-- SECTION 7 — ROUND THE CALCULATION
-- ============================================================
-- TASK:
-- Repeat Section 6, but round player_load_per_min to 2 decimals.
--
-- MEDIUM HINT:
-- Think about how you would clean up a decimal so it is easier
-- to read in a report.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type, player_load, 
duration_min, ROUND(player_load / duration_min, 2) AS player_load_per_min 
FROM session_loads;


-- ============================================================
-- SECTION 8 — CASE WHEN FOR SESSION CATEGORY
-- ============================================================
-- TASK:
-- Create a new column called session_category.
--
-- Rules:
-- Match becomes Game
-- Training becomes Field
-- Lift becomes Gym
-- Anything else becomes Other
--
-- Return:
-- athlete_name
-- session_type
-- session_category
--
-- MEDIUM HINT:
-- You are creating a new label based on an existing column.
-- This is similar to an if/then decision.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, session_type,
CASE
    WHEN session_type = 'Match' THEN 'Game'
    WHEN session_type = 'Training' THEN 'Field'
    WHEN session_type = 'Lift' THEN 'Gym'
    ELSE 'Other'
END AS session_category
FROM session_loads;


-- ============================================================
-- SECTION 9 — CASE WHEN FOR LOAD CATEGORY
-- ============================================================
-- TASK:
-- Create a new column called load_category.
--
-- Rules:
-- 700 or more = High
-- 400 to 699 = Moderate
-- Below 400 = Low
--
-- Return:
-- athlete_name
-- day_type
-- player_load
-- load_category
--
-- MEDIUM HINT:
-- Put the biggest threshold first.
-- Otherwise, SQL may classify a high load too early.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type, player_load,
CASE
    WhEN player_load >= 700 THEN 'HIGH'
    WHEN player_load >= 400 THEN 'MODERATE'
    ELSE 'LOW'
END AS load_category
FROM session_loads;


-- ============================================================
-- SECTION 10 — FILTER WITH WHERE
-- ============================================================
-- TASK:
-- Return only First Team rows.
--
-- Return:
-- athlete_name
-- team
-- day_type
-- player_load
--
-- MEDIUM HINT:
-- You are not changing the columns here.
-- You are removing rows that do not match the condition.
-- ============================================================

-- YOUR CODE HERE
SELECT athlete_name, team, day_type, player_load FROM session_loads
WHERE team = 'First Team';



-- ============================================================
-- SECTION 11 — GROUP BY ATHLETE
-- ============================================================
-- TASK:
-- Create a total player load summary for each athlete.
--
-- Return:
-- athlete_name
-- total_player_load
--
-- MEDIUM HINT:
-- You want one row per athlete.
-- That means multiple rows for the same athlete need to be combined.
-- ============================================================

-- YOUR CODE HERE


SELECT athlete_name,SUM(player_load) AS total_player_load
FROM session_loads
GROUP BY athlete_name; 

-- ============================================================
-- SECTION 12 — GROUP BY DAY TYPE
-- ============================================================
-- TASK:
-- Create a summary by day_type.
--
-- Return:
-- day_type
-- session_count
-- average_player_load
-- total_player_load
--
-- MEDIUM HINT:
-- You want one row per day type.
-- Think about which values should be counted, averaged, or totaled.
-- ============================================================

-- YOUR CODE HERE

SELECT day_type, COUNT(*) AS session_count, AVG(player_load) AS average_player_load,
SUM(player_load) AS total_player_load
FROM session_loads
GROUP BY day_type;


-- ============================================================
-- SECTION 13 — GROUP BY ATHLETE AND DAY TYPE
-- ============================================================
-- TASK:
-- Create a player load summary by athlete and day type.
--
-- Return:
-- athlete_name
-- day_type
-- session_count
-- total_player_load
-- average_player_load
--
-- MEDIUM HINT:
-- You want each athlete to have a separate row for each day type.
-- So the grouping needs to be more specific than athlete alone.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type, 
COUNT(*) AS session_count,
SUM(player_load) AS total_player_load,
AVG(player_load) AS average_player_load
FROM session_loads
GROUP BY athlete_name, day_type


-- ============================================================
-- SECTION 14 — FULL SESSION LOAD SUMMARY
-- ============================================================
-- TASK:
-- Create a fuller session load summary by athlete and day type.
--
-- Return:
-- athlete_name
-- day_type
-- session_count
-- total_duration
-- total_player_load
-- total_distance_m
-- total_hsr_m
--
-- MEDIUM HINT:
-- Any column that represents a number across multiple rows needs
-- to be summarized.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type,
COUNT(*) AS session_count,
SUM(duration_min) AS total_duration,
SUM(player_load) AS total_player_load,
SUM(total_distance_m) AS total_distance_m,
SUM(hsr_m) AS total_hsr_m
FROM session_loads
GROUP BY athlete_name, day_type


-- ============================================================
-- SECTION 15 — SORT THE SUMMARY
-- ============================================================
-- TASK:
-- Repeat Section 14.
--
-- Then sort by:
-- athlete_name A to Z
-- day_type A to Z
--
-- MEDIUM HINT:
-- Build the summary first.
-- Sorting should happen after the grouped result exists.
-- ============================================================

-- YOUR CODE HERE

SELECT athlete_name, day_type,
COUNT(*) AS session_count,
SUM(duration_min) AS total_duration,
SUM(player_load) AS total_player_load,
SUM(total_distance_m) AS total_distance_m,
SUM(hsr_m) AS total_hsr_m
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;





-- ============================================================
-- SECTION 16 — CLEAN FINAL SUMMARY NAMES
-- ============================================================
-- TASK:
-- Repeat the athlete/day type summary, but clean up the output names.
--
-- Return:
-- athlete
-- day
-- sessions
-- duration
-- total_load
-- distance
-- hsr
--
-- MEDIUM HINT:
-- This is not a new type of query.
-- You are taking a grouped summary and making the column names
-- more report-friendly.
-- ============================================================

-- YOUR CODE HERE

SELECT 
athlete_name AS athlete,
day_type AS day,
COUNT(*) AS sessions,
SUM(duration_min) AS duration,
SUM(player_load) AS total_load,
SUM(total_distance_m) AS distance,
SUM(hsr_m) AS hsr
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;


-- ============================================================
-- SECTION 17 — FINAL DAY 5 QUERY
-- ============================================================
-- TASK:
-- Create a final session load summary by athlete and day type.
--
-- Return:
-- athlete
-- day
-- sessions
-- duration
-- total_load
-- average_load
-- distance
-- hsr
-- load_category
--
-- Rules for load_category:
-- 700 or more total load = High
-- 400 to 699 total load = Moderate
-- Below 400 total load = Low
--
-- MEDIUM HINT:
-- This is the full combination:
-- clean names, grouped totals, average load, and a category.
--
-- Be careful:
-- the load category should describe the grouped total, not just
-- one individual row.
-- ============================================================

-- YOUR CODE HERE

SELECT 
athlete_name AS athlete,
day_type AS day,
COUNT(*) AS sessions,
SUM(duration_min) AS duration,
SUM(player_load) AS total_load,
AVG(player_load) AS average_load,
SUM(total_distance_m) AS distance,
SUM(hsr_m) AS hsr,
CASE
    WHEN SUM(player_load) >= 700 THEN 'HIGH'
    WHEN SUM(player_load) >= 400 THEN 'MODERATE'
    ELSE 'LOW'
END AS load_category
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;


-- ============================================================
-- SECTION 18 — FILTER THEN GROUP
-- ============================================================
-- TASK:
-- For First Team only, create a session load summary by athlete and day type.
--
-- Return:
-- athlete
-- day
-- sessions
-- total_load
-- distance
-- hsr
--
-- MEDIUM HINT:
-- First narrow the dataset.
-- Then summarize what remains.
-- ============================================================

-- YOUR CODE HERE

SELECT
athlete_name AS athlete,
day_type AS day,
COUNT(*) AS sessions,
SUM(player_load) AS total_load,
SUM(total_distance_m) AS distance,
SUM(hsr_m) AS hsr
FROM session_loads
WHERE team = 'First Team'
GROUP BY athlete_name, day_type



-- ============================================================
-- SECTION 19 — WRITE YOUR 5 BASE QUERIES
-- ============================================================
-- Write 5 clean queries on your own.
--
-- They should cover:
-- 1) SELECT with aliases
-- 2) A calculated column
-- 3) CASE WHEN
-- 4) GROUP BY athlete
-- 5) GROUP BY athlete and day_type
--
-- MEDIUM HINT:
-- These should be original attempts.
-- They can be similar to the earlier sections, but do not copy
-- the exact same query without thinking through it.
-- ============================================================


-- QUERY 1
-- YOUR CODE HERE

SELECT 
athlete_name AS athlete,
player_load AS load,
CASE
    WHEN session_type = 'Match' THEN 'Game'
    WHEN session_type = 'Training' THEN 'Field'
    WHEN session_type = 'Lift' THEN 'Gym'
    ELSE 'Other'
END AS session
FROM session_loads
WHERE session_type = 'Match';


-- QUERY 2
-- YOUR CODE HERE

SELECT athlete_name AS athlete,
day_type AS day,
player_load AS load,
CASE
    WHEN player_load >= 700 THEN 'HIGH'
    WHEN player_load >= 400 THEN 'MODERATE'
    ELSE 'LOW'
END AS load_category
FROM session_loads


-- QUERY 3
-- YOUR CODE HERE

SELECT athlete_name AS athlete,
day_type AS day,player_load AS load,
ROUND(player_load / duration_min, 2) AS load_per_min
FROM session_loads
WHERE session_type = 'Training';



-- QUERY 4
-- YOUR CODE HERE

SELECT athlete_name AS athlete,
SUM(player_load) AS total_load
FROM session_loads
WHERE team = 'Academy'
GROUP BY athlete_name;



-- QUERY 5
-- YOUR CODE HERE

SELECT athlete_name AS athlete,
day_type AS day,
SUM(player_load) AS total_load,
SUM(total_distance_m) AS distance
FROM session_loads
WHERE team = 'Academy'
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;


-- ============================================================
-- SECTION 20 — THINKING QUESTIONS
-- ============================================================
-- Answer these in comments:
--
-- 1) What does AS do?
-- 2) What does CASE WHEN do?
-- 3) Why do we use GROUP BY?
-- 4) Why does athlete_name need to be in GROUP BY if it is in SELECT?
-- 5) In sport science, when would you summarize by day_type?
-- ============================================================

-- YOUR CODE HERE

-- AS allows you to present a column with a different name without changing the original
-- CASE WHEN allows you to create a new column based on conditions from an existing column. It is like an if/then statement for SQL.
-- We use GROUP BY to combine rows that have the same value in a specified column into summary
-- Athlete_name needs to be in GROUP BY because it is not being aggregated. When you have a column in SELECT that is not being aggregated, it must be included in the GROUP BY clause.
-- In sport science, you might summarize by day_type to understand how different types of days (


-- ============================================================
-- END OF DAY 5 CHECKLIST
-- ============================================================
-- You are done when:
-- [ ] You can rename columns with aliases
-- [ ] You can create calculated columns
-- [ ] You can create categories with CASE WHEN
-- [ ] You can group by athlete
-- [ ] You can group by day_type
-- [ ] You can group by athlete and day_type together
-- [ ] You can build the final session load summary
-- [ ] You wrote 5 base queries on your own
-- ============================================================

--ALL CODE HERE
DROP TABLE IF EXISTS session_loads;

CREATE TABLE session_loads (
    athlete_name TEXT,
    team TEXT,
    date TEXT,
    session_type TEXT,
    day_type TEXT,
    duration_min INTEGER,
    player_load REAL,
    total_distance_m REAL,
    hsr_m REAL
);

INSERT INTO session_loads (
    athlete_name,
    team,
    date,
    session_type,
    day_type,
    duration_min,
    player_load,
    total_distance_m,
    hsr_m
)
VALUES
    ('Edson Mhlanga', 'First Team', '2026-04-20', 'Training', 'MD-3', 75, 520, 6200, 420),
    ('Edson Mhlanga', 'First Team', '2026-04-21', 'Training', 'MD-2', 65, 460, 5400, 310),
    ('Edson Mhlanga', 'First Team', '2026-04-22', 'Training', 'MD-1', 45, 280, 3400, 140),
    ('Edson Mhlanga', 'First Team', '2026-04-23', 'Match', 'MD', 90, 780, 9800, 760),
    ('Chris Young', 'First Team', '2026-04-20', 'Training', 'MD-3', 80, 610, 6900, 500),
    ('Chris Young', 'First Team', '2026-04-21', 'Training', 'MD-2', 70, 500, 5900, 360),
    ('Chris Young', 'First Team', '2026-04-22', 'Training', 'MD-1', 40, 250, 3100, 110),
    ('Chris Young', 'First Team', '2026-04-23', 'Match', 'MD', 90, 830, 10100, 820),
    ('Marcus Reed', 'First Team', '2026-04-20', 'Training', 'MD-3', 70, 490, 5800, 390),
    ('Marcus Reed', 'First Team', '2026-04-21', 'Training', 'MD-2', 60, 430, 5100, 290),
    ('Marcus Reed', 'First Team', '2026-04-22', 'Lift', 'MD-1', 45, 210, 1200, 0),
    ('Marcus Reed', 'First Team', '2026-04-23', 'Match', 'MD', 72, 690, 8200, 610),
    ('Jalen Price', 'Academy', '2026-04-20', 'Training', 'MD-3', 65, 430, 5200, 280),
    ('Jalen Price', 'Academy', '2026-04-21', 'Training', 'MD-2', 55, 360, 4400, 220),
    ('Jalen Price', 'Academy', '2026-04-22', 'Training', 'MD-1', 35, 190, 2600, 80),
    ('Jalen Price', 'Academy', '2026-04-23', 'Match', 'MD', 85, 690, 9100, 700);

SELECT *
FROM session_loads;

SELECT athlete_name, date, day_type, player_load
FROM session_loads;

SELECT athlete_name AS athlete, player_load AS load, total_distance_m AS distance
FROM session_loads;

SELECT athlete_name, day_type, player_load, duration_min, player_load / duration_min AS player_load_per_min
FROM session_loads;

SELECT athlete_name, day_type, player_load, duration_min, ROUND(player_load / duration_min, 2) AS player_load_per_min
FROM session_loads;

SELECT athlete_name, session_type,
    CASE
        WHEN session_type = 'Match' THEN 'Game'
        WHEN session_type = 'Training' THEN 'Field'
        WHEN session_type = 'Lift' THEN 'Gym'
        ELSE 'Other'
    END AS session_category
FROM session_loads;

SELECT athlete_name, day_type, player_load,
    CASE
        WHEN player_load >= 700 THEN 'HIGH'
        WHEN player_load >= 400 THEN 'MODERATE'
        ELSE 'LOW'
    END AS load_category
FROM session_loads;

SELECT athlete_name, team, day_type, player_load
FROM session_loads
WHERE team = 'First Team';

SELECT athlete_name, SUM(player_load) AS total_player_load
FROM session_loads
GROUP BY athlete_name;

SELECT day_type, COUNT(*) AS session_count, AVG(player_load) AS average_player_load, SUM(player_load) AS total_player_load
FROM session_loads
GROUP BY day_type;

SELECT athlete_name, day_type, COUNT(*) AS session_count, SUM(player_load) AS total_player_load, AVG(player_load) AS average_player_load
FROM session_loads
GROUP BY athlete_name, day_type;

SELECT athlete_name, day_type, COUNT(*) AS session_count, SUM(duration_min) AS total_duration, SUM(player_load) AS total_player_load, SUM(total_distance_m) AS total_distance_m, SUM(hsr_m) AS total_hsr_m
FROM session_loads
GROUP BY athlete_name, day_type;

SELECT athlete_name, day_type, COUNT(*) AS session_count, SUM(duration_min) AS total_duration, SUM(player_load) AS total_player_load, SUM(total_distance_m) AS total_distance_m, SUM(hsr_m) AS total_hsr_m
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;

SELECT 
    athlete_name AS athlete,
    day_type AS day,
    COUNT(*) AS sessions,
    SUM(duration_min) AS duration,
    SUM(player_load) AS total_load,
    SUM(total_distance_m) AS distance,
    SUM(hsr_m) AS hsr
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;

SELECT 
    athlete_name AS athlete,
    day_type AS day,
    COUNT(*) AS sessions,
    SUM(duration_min) AS duration,
    SUM(player_load) AS total_load,
    AVG(player_load) AS average_load,
    SUM(total_distance_m) AS distance,
    SUM(hsr_m) AS hsr,
    CASE
        WHEN SUM(player_load) >= 700 THEN 'HIGH'
        WHEN SUM(player_load) >= 400 THEN 'MODERATE'
        ELSE 'LOW'
    END AS load_category
FROM session_loads
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;

SELECT
    athlete_name AS athlete,
    day_type AS day,
    COUNT(*) AS sessions,
    SUM(player_load) AS total_load,
    SUM(total_distance_m) AS distance,
    SUM(hsr_m) AS hsr
FROM session_loads
WHERE team = 'First Team'
GROUP BY athlete_name, day_type;

SELECT 
    athlete_name AS athlete,
    player_load AS load,
    CASE
        WHEN session_type = 'Match' THEN 'Game'
        WHEN session_type = 'Training' THEN 'Field'
        WHEN session_type = 'Lift' THEN 'Gym'
        ELSE 'Other'
    END AS session
FROM session_loads
WHERE session_type = 'Match';

SELECT 
    athlete_name AS athlete,
    day_type AS day,
    player_load AS load,
    CASE
        WHEN player_load >= 700 THEN 'HIGH'
        WHEN player_load >= 400 THEN 'MODERATE'
        ELSE 'LOW'
    END AS load_category
FROM session_loads;

SELECT 
    athlete_name AS athlete,
    day_type AS day,
    player_load AS load,
    ROUND(player_load / duration_min, 2) AS load_per_min
FROM session_loads
WHERE session_type = 'Training';

SELECT 
    athlete_name AS athlete,
    SUM(player_load) AS total_load
FROM session_loads
WHERE team = 'Academy'
GROUP BY athlete_name;

SELECT 
    athlete_name AS athlete,
    day_type AS day,
    SUM(player_load) AS total_load,
    SUM(total_distance_m) AS distance
FROM session_loads
WHERE team = 'Academy'
GROUP BY athlete_name, day_type
ORDER BY athlete_name ASC, day_type ASC;