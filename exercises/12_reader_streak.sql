WITH ordered AS (
    SELECT r.name,
           l.issued_at,
           lag(l.issued_at) OVER (PARTITION BY l.reader_id ORDER BY l.issued_at) AS previous
    FROM loans AS l
    JOIN readers AS r ON r.id = l.reader_id
)
SELECT name, issued_at, issued_at - previous AS days_since_previous
FROM ordered
WHERE previous IS NOT NULL
ORDER BY name, issued_at;
