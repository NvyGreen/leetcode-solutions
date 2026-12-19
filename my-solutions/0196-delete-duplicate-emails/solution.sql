# Write your MySQL query statement below
WITH Duplicates AS (
    SELECT id,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS dupes
    FROM Person
)
DELETE FROM Person
WHERE id IN (
    SELECT id
    FROM Duplicates
    WHERE dupes > 1
);
