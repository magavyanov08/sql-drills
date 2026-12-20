def test_01_books_after_1950(run):
    assert run("01_books_after_1950") == [
        ("Властелин колец", "1954"),
        ("Солярис", "1961"),
        ("Трудно быть богом", "1964"),
        ("Дюна", "1965"),
        ("Пикник на обочине", "1972"),
    ]


def test_02_books_with_genre(run):
    rows = run("02_books_with_genre")
    assert len(rows) == 10
    assert rows[0] == ("Мы", "Антиутопия")
    assert [title for title, genre in rows if genre == "Фантастика"] == [
        "Дюна",
        "Пикник на обочине",
        "Солярис",
        "Трудно быть богом",
    ]


def test_03_books_per_genre_includes_all_genres(run):
    assert run("03_books_per_genre") == [
        ("Фантастика", "4"),
        ("Классика", "2"),
        ("Фэнтези", "2"),
        ("Антиутопия", "1"),
        ("Детектив", "1"),
    ]


def test_04_books_with_several_authors(run):
    assert run("04_books_with_authors") == [
        ("Пикник на обочине", "Аркадий Стругацкий, Борис Стругацкий"),
        ("Трудно быть богом", "Аркадий Стругацкий, Борис Стругацкий"),
    ]


def test_05_average_rating(run):
    assert run("05_average_rating") == [
        ("Дюна", "4.67", "3"),
        ("Пикник на обочине", "4.50", "2"),
        ("Хоббит", "4.00", "2"),
    ]


def test_06_never_loaned(run):
    assert run("06_never_loaned") == [("Властелин колец",), ("Идиот",), ("Мы",), ("Трудно быть богом",)]


def test_07_overdue_on_date(run):
    assert run("07_overdue_on_date") == [("Айгерим Сапарова", "Солярис", "5")]


def test_08_available_copies(run):
    rows = dict(run("08_available_copies"))
    assert rows["Дюна"] == "2"
    assert rows["Хоббит"] == "4"
    assert rows["Властелин колец"] == "0"
    assert len(rows) == 10


def test_09_readers_activity(run):
    assert run("09_readers_activity") == [
        ("Айгерим Сапарова", "3", "0"),
        ("Данияр Ахметов", "3", "2"),
        ("Мария Ким", "3", "0"),
        ("Тимур Беков", "1", "0"),
        ("Ольга Ли", "0", "0"),
    ]


def test_10_loans_per_month(run):
    assert run("10_loans_per_month") == [("2026-02", "3"), ("2026-03", "7")]


def test_11_best_book_in_genre(run):
    assert run("11_rank_in_genre") == [
        ("Детектив", "Убийство в «Восточном экспрессе»", "3.00", "1"),
        ("Классика", "Преступление и наказание", "5.00", "1"),
        ("Фантастика", "Дюна", "4.67", "1"),
        ("Фэнтези", "Хоббит", "4.00", "1"),
    ]


def test_12_days_between_loans(run):
    assert run("12_reader_streak") == [
        ("Айгерим Сапарова", "2026-03-01", "19"),
        ("Айгерим Сапарова", "2026-03-11", "10"),
        ("Данияр Ахметов", "2026-03-02", "18"),
        ("Данияр Ахметов", "2026-03-21", "19"),
        ("Мария Ким", "2026-03-05", "32"),
        ("Мария Ким", "2026-03-19", "14"),
    ]
