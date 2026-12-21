SELECT b.title, g.name AS genre
FROM books AS b
JOIN genres AS g ON g.id = b.genre_id
ORDER BY g.name, b.title;
