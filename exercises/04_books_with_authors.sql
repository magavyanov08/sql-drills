SELECT b.title, string_agg(a.name, ', ' ORDER BY a.name) AS authors
FROM books AS b
JOIN book_authors AS ba ON ba.book_id = b.id
JOIN authors AS a ON a.id = ba.author_id
GROUP BY b.id, b.title
HAVING count(*) > 1
ORDER BY b.title;
