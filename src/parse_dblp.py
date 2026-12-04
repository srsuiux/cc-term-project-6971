"""Stream the DBLP XML file into CSV files matching sql/schema.sql."""

import argparse
import csv
import gzip
from pathlib import Path

from lxml import etree

# "www" records (person home pages) are not publications and are skipped.
PUBLICATION_TYPES = {
    "article", "inproceedings", "proceedings", "book",
    "incollection", "phdthesis", "mastersthesis",
}

# record type -> (field holding the venue name, venue kind)
VENUE_FIELDS = {
    "article": ("journal", "journal"),
    "inproceedings": ("booktitle", "conference"),
    "proceedings": ("booktitle", "conference"),
    "incollection": ("booktitle", "book"),
}

TABLES = {
    "venue": ["id", "name", "kind"],
    "publication": ["id", "dblp_key", "type", "title", "year", "venue_id",
                    "pages", "volume", "number", "ee"],
    "author": ["id", "name"],
    "publication_author": ["publication_id", "author_id", "author_order"],
}


def text_of(element):
    """Full text of an element, including inline markup such as <i> or <sub>."""
    if element is None:
        return None
    return "".join(element.itertext()).strip() or None


def iter_records(path):
    """Yield publication elements one at a time, freeing each after use.

    The DTD named in the XML file (dblp.dtd) must sit next to it, because it
    defines the character entities used in names and titles.
    """
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rb") as source:
        context = etree.iterparse(
            source, events=("end",), load_dtd=True, resolve_entities=True,
            no_network=True, huge_tree=True,
        )
        for _, element in context:
            parent = element.getparent()
            if parent is None or parent.getparent() is not None:
                continue  # only direct children of the root are records
            if element.tag in PUBLICATION_TYPES:
                yield element
            element.clear()
            while element.getprevious() is not None:
                del parent[0]


def iter_rows(xml_path, limit=None):
    """Yield (table, row) pairs for every row of every table."""
    author_ids, venue_ids = {}, {}
    publication_id = 0

    for record in iter_records(xml_path):
        if limit is not None and publication_id >= limit:
            break
        publication_id += 1

        venue_id = None
        if record.tag in VENUE_FIELDS:
            field, kind = VENUE_FIELDS[record.tag]
            venue = text_of(record.find(field))
            if venue:
                venue_id = venue_ids.get((venue, kind))
                if venue_id is None:
                    venue_id = venue_ids[venue, kind] = len(venue_ids) + 1
                    yield "venue", [venue_id, venue, kind]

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

        names = filter(None, map(text_of, record.findall("author")))
        for order, author in enumerate(names, start=1):
            author_id = author_ids.get(author)
            if author_id is None:
                author_id = author_ids[author] = len(author_ids) + 1
                yield "author", [author_id, author]
            yield "publication_author", [publication_id, author_id, order]


def parse(xml_path, out_dir, limit=None):
    """Write one CSV per table and return the number of rows in each."""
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
