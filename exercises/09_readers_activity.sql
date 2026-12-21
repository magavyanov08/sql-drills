SELECT r.name,
       count(l.id) AS loans,
       count(l.id) FILTER (WHERE l.returned_at > l.due_at) AS returned_late
FROM readers AS r
LEFT JOIN loans AS l ON l.reader_id = r.id
GROUP BY r.id, r.name
ORDER BY loans DESC, r.name;
