def q1() -> str:
    """Q1 — Return all (book, title) pairs.

    SPARQL equivalent: SELECT ?book ?title for every :Book with a :title.
    Cypher must return two columns named `book` and `title`. `book` is the
    Book entity's `id` (e.g., 'book:1'). Result set: 5 rows.
    """
    return """
    MATCH (b:Book)
    RETURN b.id AS book, b.title AS title
    """


def q2() -> str:
    """Q2 — Return (book, year) pairs filtered to books published after 2010.

    SPARQL equivalent: SELECT ?book ?year WHERE { ... FILTER (?year > 2010) }.
    Strict greater-than. Cypher must return columns named `book` (id string)
    and `year` (int). On the fixture: 1 row.
    """
    return """
    MATCH (b:Book)
    WHERE b.year > 2010
    RETURN b.id AS book, b.year AS year
    """


def q3() -> str:
    """Q3 — Return all (book, author_name) pairs.

    SPARQL equivalent: one row per (book, author) edge; books with multiple
    authors produce multiple rows. Cypher must return columns named `book`
    (id string) and `author_name` (the Author's `name` property).
    On the fixture: 7 rows.
    """
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    RETURN b.id AS book, a.name AS author_name
    """


def q4() -> str:
    return """
    MATCH (b:Book)
    OPTIONAL MATCH (b)-[:ON_TOPIC]->(t:Topic)
    RETURN b.id AS book, t.name AS topic
    """




def q5() -> str:
    """Q5 — Return TRUE iff any book has more than one author.

    SPARQL equivalent: ASK with FILTER(?a1 != ?a2) over two distinct author
    bindings on the same book. Cypher must return a single column named
    `result` containing a single boolean row. Use a pattern that detects
    "exists a book with >=2 distinct authors" without enumerating them.

    On the fixture, book:1 (Hunt + Thomas) and book:5 (Fowler + Martin)
    both have multiple authors, so the expected value is TRUE.
    """
    return """
    MATCH (b:Book)-[:AUTHORED_BY]->(a:Author)
    WITH b, count(DISTINCT a) AS author_count
    RETURN any(count IN collect(author_count) WHERE count > 1) AS result
    """