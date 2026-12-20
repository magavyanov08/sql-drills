SELECT b.title, b.copies - count(l.id) AS available
FROM books AS b
LEFT JOIN loans AS l ON l.book_id = b.id AND l.returned_at IS NULL
GROUP BY b.id, b.title, b.copies
ORDER BY available, b.title;
