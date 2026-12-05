import sqlite3

from test_parse_dblp import xml_path  # noqa: F401  (fixture; sets sys.path)

from load_db import load
from run_queries import read_queries


def test_load_and_query(xml_path, tmp_path):  # noqa: F811
    db = tmp_path / "dblp.db"
    counts = load(xml_path, db)
    assert counts == {"venue": 2, "publication": 3, "author": 2,
                      "publication_author": 3}
    assert load(xml_path, db) == counts  # reloading replaces, not appends

    connection = sqlite3.connect(db)
    params = {"author": "Wei Wang 0001", "keyword": "second"}
    results = {name: connection.execute(sql, params).fetchall()
               for name, sql in read_queries().items()}

    # An author listed twice on one paper still counts that paper once.
    connection.execute(
        "INSERT INTO publication_author "
        "SELECT publication_id, author_id, author_order + 100 "
        "FROM publication_author")
    for name in ("top_authors", "coauthors"):
        assert connection.execute(
            read_queries()[name], params).fetchall() == results[name]
    connection.close()

    assert results["top_authors"][0] == ("Wei Wang 0001", 2)
    assert results["coauthors"] == [("Jürgen Example", 1)]
    assert results["title_search"] == [(2021, "Second.")]
    assert len(results) == 5
