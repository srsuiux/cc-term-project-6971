"""Run and time the example queries in sql/queries.sql."""

import argparse
import re
import sqlite3
import time
from pathlib import Path

QUERIES = Path(__file__).resolve().parents[1] / "sql" / "queries.sql"


# Read sql/queries.sql and split it into separate queries.
#
# Each query starts with a "-- name:" line. The result maps each name to the
# text below it, up to the next "-- name:" line.
def read_queries():
    sections = re.split(r"^-- name:", QUERIES.read_text(encoding="utf-8"),
                        flags=re.MULTILINE)[1:]
    return {name.strip(): sql.strip()
            for name, sql in (s.split("\n", 1) for s in sections)}


# Command-line entry point.
#
# Runs every example query, and prints how long each one took followed by its
# rows. The database is opened read-only. --author is used by the co-author
# query and --keyword by the title search.
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="data/dblp.db", help="database file")
    parser.add_argument("--author", default="Wei Wang 0001")
    parser.add_argument("--keyword", default="cloud")
    args = parser.parse_args()
    params = {"author": args.author, "keyword": args.keyword}

    connection = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    try:
        for name, sql in read_queries().items():
            start = time.perf_counter()
            rows = connection.execute(sql, params).fetchall()
            print(f"\n== {name} ({time.perf_counter() - start:.3f} s)")
            for row in rows:
                print(" | ".join(map(str, row)))
    finally:
        connection.close()


if __name__ == "__main__":
    main()
