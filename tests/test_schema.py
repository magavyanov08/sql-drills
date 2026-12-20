import psycopg
import pytest

VIOLATIONS = [
    ("INSERT INTO books (title, year, genre_id) VALUES ('Будущее', 2200, 1)", psycopg.errors.CheckViolation),
    ("INSERT INTO books (title, year, genre_id, copies) VALUES ('Минус', 2000, 1, -1)", psycopg.errors.CheckViolation),
    ("INSERT INTO books (title, year, genre_id) VALUES ('Без жанра', 2000, 999)", psycopg.errors.ForeignKeyViolation),
    ("INSERT INTO readers (name, email, joined_at) VALUES ('Дубль', 'maria@example.com', '2026-01-01')", psycopg.errors.UniqueViolation),
    ("INSERT INTO loans (book_id, reader_id, issued_at, due_at) VALUES (1, 1, '2026-04-10', '2026-04-01')", psycopg.errors.CheckViolation),
    ("INSERT INTO reviews (book_id, reader_id, rating) VALUES (2, 2, 6)", psycopg.errors.CheckViolation),
    ("INSERT INTO reviews (book_id, reader_id, rating) VALUES (1, 1, 4)", psycopg.errors.UniqueViolation),
    ("DELETE FROM authors WHERE id = 1", psycopg.errors.ForeignKeyViolation),
]


@pytest.mark.parametrize(("sql", "error"), VIOLATIONS)
def test_constraints_reject_bad_data(conn, sql, error):
    with pytest.raises(error):
        with conn.transaction():
            conn.execute(sql)


def test_transaction_rolls_back_as_a_whole(conn):
    before = conn.execute("SELECT count(*) FROM loans").fetchone()[0]
    with pytest.raises(psycopg.errors.CheckViolation):
        with conn.transaction():
            conn.execute("INSERT INTO loans (book_id, reader_id, issued_at, due_at) VALUES (5, 5, '2026-04-01', '2026-04-15')")
            conn.execute("UPDATE books SET copies = copies - 2 WHERE id = 5")
    assert conn.execute("SELECT count(*) FROM loans").fetchone()[0] == before
    assert conn.execute("SELECT copies FROM books WHERE id = 5").fetchone()[0] == 1


def test_deleting_book_cascades_to_links(conn):
    with conn.transaction(force_rollback=True):
        conn.execute("DELETE FROM books WHERE id = 10")
        assert conn.execute("SELECT count(*) FROM book_authors WHERE book_id = 10").fetchone()[0] == 0


def _plan(conn, sql):
    with conn.transaction(force_rollback=True):
        conn.execute("SET LOCAL enable_seqscan = off")
        return "\n".join(row[0] for row in conn.execute(f"EXPLAIN {sql}").fetchall())


def test_partial_index_serves_overdue_search(conn):
    plan = _plan(conn, "SELECT id FROM loans WHERE returned_at IS NULL AND due_at < DATE '2026-03-30'")
    assert "loans_open_due_idx" in plan


def test_composite_index_serves_reader_history(conn):
    plan = _plan(conn, "SELECT issued_at FROM loans WHERE reader_id = 1 ORDER BY issued_at")
    assert "loans_reader_issued_idx" in plan
