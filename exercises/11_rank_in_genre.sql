SELECT genre, title, avg_rating, rank
FROM (
    SELECT g.name AS genre,
           b.title,
           round(avg(r.rating), 2) AS avg_rating,
           dense_rank() OVER (PARTITION BY g.id ORDER BY avg(r.rating) DESC) AS rank
    FROM books AS b
    JOIN genres AS g ON g.id = b.genre_id
    JOIN reviews AS r ON r.book_id = b.id
    GROUP BY g.id, g.name, b.id, b.title
) AS ranked
WHERE rank = 1
ORDER BY genre, title;
