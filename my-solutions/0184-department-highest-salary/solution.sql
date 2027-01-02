# Write your MySQL query statement below
WITH SalaryRank AS (
    SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary,
        RANK() OVER (PARTITION BY d.name ORDER BY e.salary DESC) AS Rnk
    FROM Employee e
    JOIN Department d ON e.departmentId = d.id
)
SELECT Department, Employee, Salary
FROM SalaryRank
WHERE Rnk = 1;
