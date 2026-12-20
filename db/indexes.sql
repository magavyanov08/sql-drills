CREATE INDEX loans_open_due_idx ON loans (due_at) WHERE returned_at IS NULL;
CREATE INDEX loans_reader_issued_idx ON loans (reader_id, issued_at);
CREATE INDEX books_genre_idx ON books (genre_id);
