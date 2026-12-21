SELECT r.name, b.title, (DATE '2026-03-30' - l.due_at) AS days_overdue
FROM loans AS l
JOIN readers AS r ON r.id = l.reader_id
JOIN books AS b ON b.id = l.book_id
WHERE l.returned_at IS NULL AND l.due_at < DATE '2026-03-30'
ORDER BY days_overdue DESC;
