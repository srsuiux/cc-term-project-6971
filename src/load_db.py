"""Load the DBLP XML file into a SQLite database."""

import argparse
import sqlite3
from pathlib import Path

from parse_dblp import TABLES, iter_rows

SQL_DIR = Path(__file__).resolve().parents[1] / "sql"
BATCH_SIZE = 10_000


def run_script(connection, name):
    connection.executescript((SQL_DIR / name).read_text(encoding="utf-8"))


def load(xml_path, db_path, limit=None, indexes=True):
    """Rebuild the database from the XML and return row counts per table."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    try:
        # The database can always be rebuilt, so trade durability for speed.
        connection.execute("PRAGMA journal_mode = OFF")
        connection.execute("PRAGMA synchronous = OFF")
        run_script(connection, "schema.sql")

        inserts = {
            table: f"INSERT INTO {table} ({', '.join(columns)}) "
                   f"VALUES ({', '.join('?' * len(columns))})"
            for table, columns in TABLES.items()
        }
        batches = {table: [] for table in TABLES}

        def flush(table):
            connection.executemany(inserts[table], batches[table])
            batches[table].clear()

        for table, row in iter_rows(xml_path, limit):
            batches[table].append(row)
            if len(batches[table]) >= BATCH_SIZE:
                flush(table)
        for table in TABLES:
            flush(table)
        connection.commit()

        if indexes:
            run_script(connection, "indexes.sql")
        broken = connection.execute("PRAGMA foreign_key_check").fetchone()
        if broken:
            raise RuntimeError(f"foreign key violation: {broken}")

        return {table: connection.execute(
            f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in TABLES}
    finally:
        connection.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml", help="path to dblp.xml or dblp.xml.gz")
    parser.add_argument("--db", default="data/dblp.db", help="database file")
    parser.add_argument("--limit", type=int, help="stop after N publications")
    parser.add_argument("--no-indexes", action="store_true",
                        help="skip indexes, to time queries without them")
    args = parser.parse_args()
    counts = load(args.xml, args.db, args.limit, not args.no_indexes)
    for table, count in counts.items():
        print(f"{table}: {count}")


if __name__ == "__main__":
    main()
