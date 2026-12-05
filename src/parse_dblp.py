"""Stream the DBLP XML file into CSV files matching sql/schema.sql."""

import argparse
import csv
import gzip
from pathlib import Path

from lxml import etree

# Record types that count as publications. "www" records (person home pages)
# and anything else under the root are skipped.
PUBLICATION_TYPES = {
    "article", "inproceedings", "proceedings", "book",
    "incollection", "phdthesis", "mastersthesis",
}

# Where each record type keeps its venue name, and what kind of venue it is:
#   record type -> (XML field, venue kind)
# Record types not listed here get no venue.
VENUE_FIELDS = {
    "article": ("journal", "journal"),
    "inproceedings": ("booktitle", "conference"),
    "proceedings": ("booktitle", "conference"),
    "incollection": ("booktitle", "book"),
}

# Column names of every table, in the order the row values are produced.
# The loader and the CSV writer both rely on this order.
TABLES = {
    "venue": ["id", "name", "kind"],
    "publication": ["id", "dblp_key", "type", "title", "year", "venue_id",
                    "pages", "volume", "number", "ee"],
    "author": ["id", "name"],
    "publication_author": ["publication_id", "author_id", "author_order"],
}


# Return all the text inside an XML element.
#
# Titles can contain inline markup such as <i> or <sub>, so the text of the
# element and of everything inside it is joined together.
# Returns None if the element is missing or empty.
def text_of(element):
    if element is None:
        return None
    return "".join(element.itertext()).strip() or None


# Read the XML file and yield one publication record at a time.
#
# The file is several GB, so it is never loaded whole. Each record is cleared
# from memory as soon as the caller has finished with it. Both plain .xml and
# compressed .gz files are accepted.
#
# dblp.dtd must be in the same folder as the XML file, because it defines the
# special characters used in names and titles (such as &uuml;).
def iter_records(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rb") as source:
        context = etree.iterparse(
            source, events=("end",), load_dtd=True, resolve_entities=True,
            no_network=True, huge_tree=True,
        )
        for _, element in context:
            # Only direct children of the root are records. Fields such as
            # <author> are left alone until their record is complete.
            parent = element.getparent()
            if parent is None or parent.getparent() is not None:
                continue

            if element.tag in PUBLICATION_TYPES:
                yield element

            # Free the record and the ones before it.
            element.clear()
            while element.getprevious() is not None:
                del parent[0]


# Look up the number given to a venue or author, creating one if needed.
#
# `ids` maps each key seen so far to its number. Numbers start at 1.
# Returns (number, is_new), so the caller knows whether to add a new row.
def get_id(ids, key):
    if key in ids:
        return ids[key], False
    ids[key] = len(ids) + 1
    return ids[key], True


# Turn the XML file into table rows.
#
# Yields (table name, row values) pairs. A venue or author row is yielded only
# the first time it is seen, and always before the rows that refer to it.
# `limit` stops after that many publications, which is useful for samples.
def iter_rows(xml_path, limit=None):
    author_ids, venue_ids = {}, {}

    for publication_id, record in enumerate(iter_records(xml_path), start=1):
        if limit is not None and publication_id > limit:
            break

        # Venue: identified by its name and kind together.
        venue_id = None
        if record.tag in VENUE_FIELDS:
            field, kind = VENUE_FIELDS[record.tag]
            venue = text_of(record.find(field))
            if venue:
                venue_id, is_new = get_id(venue_ids, (venue, kind))
                if is_new:
                    yield "venue", [venue_id, venue, kind]

        # The publication itself. If a field repeats, the first one is used.
        year = text_of(record.find("year"))
        yield "publication", [
            publication_id,
            record.get("key"),
            record.tag,
            text_of(record.find("title")),
            int(year) if year and year.isdecimal() else None,
            venue_id,
            *(text_of(record.find(f))
              for f in ("pages", "volume", "number", "ee")),
        ]

        # Authors, numbered in the order they appear on the publication.
        names = filter(None, map(text_of, record.findall("author")))
        for order, name in enumerate(names, start=1):
            author_id, is_new = get_id(author_ids, name)
            if is_new:
                yield "author", [author_id, name]
            yield "publication_author", [publication_id, author_id, order]


# Write the data to CSV files, one file per table.
#
# Each file starts with a header row. Returns the number of data rows written
# to each table.
def parse(xml_path, out_dir, limit=None):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = {name: open(out_dir / f"{name}.csv", "w", newline="",
                        encoding="utf-8") for name in TABLES}
    counts = dict.fromkeys(TABLES, 0)
    try:
        writers = {name: csv.writer(f) for name, f in files.items()}
        for name, columns in TABLES.items():
            writers[name].writerow(columns)
        for table, row in iter_rows(xml_path, limit):
            writers[table].writerow(row)
            counts[table] += 1
    finally:
        for f in files.values():
            f.close()
    return counts


# Command-line entry point.
#
# Reads the arguments, writes the CSV files and prints the row counts.
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml", help="path to dblp.xml or dblp.xml.gz")
    parser.add_argument("--out", default="data/csv", help="output directory")
    parser.add_argument("--limit", type=int, help="stop after N publications")
    args = parser.parse_args()

    for table, count in parse(args.xml, args.out, args.limit).items():
        print(f"{table}: {count}")


if __name__ == "__main__":
    main()
