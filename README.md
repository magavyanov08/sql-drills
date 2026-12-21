# sql-drills

Упражнения по SQL (PostgreSQL 16) с автотестами — курс «Современные веб-технологии» (WEB 3210), неделя 10. Предметная область — библиотека BookNest: 7 таблиц, связи 1:N (жанр → книги, читатель → выдачи) и M:N (книги ↔ авторы, книги ↔ читатели через отзывы).

- `db/schema.sql` — DDL с ограничениями `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `CHECK`, `ON DELETE CASCADE / RESTRICT`
- `db/seed.sql` — тестовые данные
- `db/indexes.sql` — индексы под запросы 07 и 12
- `exercises/*.sql` — 12 запросов возрастающей сложности
- `tests/` — pytest: каждый запрос сверяется с ожидаемым результатом, отдельно проверяются ограничения, откат транзакции и использование индексов в плане

| № | Файл | Задача | Что тренирует |
|---|---|---|---|
| 1 | `01_books_after_1950.sql` | книги после 1950 года | `WHERE`, `ORDER BY` |
| 2 | `02_books_with_genre.sql` | книги с названием жанра | `JOIN` |
| 3 | `03_books_per_genre.sql` | количество книг в каждом жанре, включая пустые | `LEFT JOIN`, `GROUP BY` |
| 4 | `04_books_with_authors.sql` | книги с несколькими авторами | M:N, `string_agg`, `HAVING` |
| 5 | `05_average_rating.sql` | средний рейтинг книг с ≥ 2 отзывами | `avg`, `round`, `HAVING` |
| 6 | `06_never_loaned.sql` | книги, которые ни разу не выдавали | `NOT EXISTS` |
| 7 | `07_overdue_on_date.sql` | просрочки на 30.03.2026 | арифметика дат |
| 8 | `08_available_copies.sql` | свободные экземпляры | условие в `ON` для `LEFT JOIN` |
| 9 | `09_readers_activity.sql` | выдачи и возвраты с опозданием по читателям | `count(*) FILTER` |
| 10 | `10_loans_per_month.sql` | выдачи по месяцам | `date_trunc`, `to_char` |
| 11 | `11_rank_in_genre.sql` | лучшая книга в каждом жанре | оконная `dense_rank()` |
| 12 | `12_reader_streak.sql` | дни между выдачами одного читателя | CTE, `lag()` |

## Индексы

- `loans_open_due_idx` — частичный индекс по `due_at` только для невозвращённых книг: поиск просрочек (запрос 07) читает лишь открытые выдачи.
- `loans_reader_issued_idx` — составной `(reader_id, issued_at)`: история читателя (запрос 12) идёт по индексу уже в нужном порядке, без сортировки.
- `books_genre_idx` — внешний ключ `books.genre_id`, PostgreSQL не индексирует его сам.

## Запуск

Нужен PostgreSQL 16 и Python 3.12.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
pytest -v
```

Тесты сами создают и удаляют базу `sql_drills_test` (с сортировкой `C`, чтобы порядок строк не зависел от локали). CI поднимает `postgres:16-alpine` как сервис и запускает `ruff` и `pytest`.
