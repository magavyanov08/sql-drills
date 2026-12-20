SELECT b.title, round(avg(r.rating), 2) AS avg_rating, count(*) AS reviews
FROM books AS b
JOIN reviews AS r ON r.book_id = b.id
GROUP BY b.id, b.title
HAVING count(*) >= 2
ORDER BY avg_rating DESC, b.title;
