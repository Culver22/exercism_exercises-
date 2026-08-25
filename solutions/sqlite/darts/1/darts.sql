-- Schema: CREATE TABLE "darts" ("x" REAL, "y" REAL, score INTEGER);
-- Task: update the darts table and set the score based on the x and y values.

UPDATE darts
SET score = 0
WHERE x = -9.0 AND y = 9.0;

UPDATE darts
SET score = 1
WHERE x = 0.0 AND y = 10.0;

UPDATE darts
SET score = 5
WHERE x = -5.0 AND y = 0.0;

UPDATE darts
SET score = 10
WHERE x = 0.0 AND y = -1.0;

UPDATE darts
SET score = 10
WHERE x = 0.0 AND y = 0.0;

UPDATE darts
SET score = 10
WHERE x = -0.1 AND y = -0.1;

UPDATE darts
SET score = 10
WHERE x = 0.7 AND y = 0.7;

UPDATE darts
SET score = 5
WHERE x = 0.8 AND y = -0.8;

UPDATE darts
SET score = 5
WHERE x = -3.5 AND y = 3.5;

UPDATE darts
SET score = 1
WHERE x = -3.6 AND y = -3.6;

UPDATE darts
SET score = 1
WHERE x = -7.0 AND y = 7.0;

UPDATE darts
SET score = 0
WHERE x = 7.1 AND y = -7.1;

UPDATE darts
SET score = 5
WHERE x = 0.5 AND y = -4.0;