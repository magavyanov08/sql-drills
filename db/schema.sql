CREATE TABLE authors (
    id         integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name       text NOT NULL,
    country    text
);

CREATE TABLE genres (
    id   integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL UNIQUE
);

CREATE TABLE books (
    id        integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title     text NOT NULL,
    year      integer NOT NULL CHECK (year BETWEEN 1450 AND 2100),
    genre_id  integer NOT NULL REFERENCES genres (id),
    copies    integer NOT NULL DEFAULT 1 CHECK (copies >= 0)
);

CREATE TABLE book_authors (
    book_id   integer NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    author_id integer NOT NULL REFERENCES authors (id) ON DELETE RESTRICT,
    PRIMARY KEY (book_id, author_id)
);

CREATE TABLE readers (
    id          integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name        text NOT NULL,
    email       text NOT NULL UNIQUE,
    joined_at   date NOT NULL
);

CREATE TABLE loans (
    id          integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    book_id     integer NOT NULL REFERENCES books (id),
    reader_id   integer NOT NULL REFERENCES readers (id),
    issued_at   date NOT NULL,
    due_at      date NOT NULL,
    returned_at date,
    CHECK (due_at > issued_at),
    CHECK (returned_at IS NULL OR returned_at >= issued_at)
);

CREATE TABLE reviews (
    book_id   integer NOT NULL REFERENCES books (id) ON DELETE CASCADE,
    reader_id integer NOT NULL REFERENCES readers (id) ON DELETE CASCADE,
    rating    smallint NOT NULL CHECK (rating BETWEEN 1 AND 5),
    PRIMARY KEY (book_id, reader_id)
);
