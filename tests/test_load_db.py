"""Tests for the loader (src/load_db.py) and the example queries."""

import sqlite3

from load_db import load
from run_queries import read_queries


# Load the sample file into a database and run every example query.
#
# Also checks that loading twice replaces the data, and that an author listed
# twice on one paper does not count that paper twice.
def test_load_and_query(xml_path, tmp_path):
    db = tmp_path / "dblp.db"
    counts = load(xml_path, db)
    assert counts == {"venue": 2, "publication": 3, "author": 2,
                      "publication_author": 3}
    assert load(xml_path, db) == counts  # reloading replaces, not appends

    connection = sqlite3.connect(db)
    queries = read_queries()
    params = {"author": "Wei Wang 0001", "keyword": "second"}
    results = {name: connection.execute(sql, params).fetchall()
               for name, sql in queries.items()}

    assert len(results) == 5
    assert results["top_authors"][0] == ("Wei Wang 0001", 2)
    assert results["coauthors"] == [("Jürgen Example", 1)]
    assert results["title_search"] == [(2021, "Second.")]

    # List every author a second time on each paper; counts must not change.
    connection.execute(
        "INSERT INTO publication_author "
        "SELECT publication_id, author_id, author_order + 100 "
        "FROM publication_author")
    for name in ("top_authors", "coauthors"):
        assert connection.execute(
            queries[name], params).fetchall() == results[name]
    connection.close()
