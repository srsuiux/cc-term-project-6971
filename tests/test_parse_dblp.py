"""Tests for the XML parser (src/parse_dblp.py)."""

import csv

from parse_dblp import parse


# Read one of the CSV files written by the parser as a list of rows.
def read(directory, table):
    with open(directory / f"{table}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Parse the sample file and check the output.
#
# Covers row counts, inline markup and quotes in titles, empty fields,
# special characters in names, and the order of authors.
def test_parse(xml_path, tmp_path):
    out = tmp_path / "csv"
    counts = parse(xml_path, out)

    assert counts == {"venue": 2, "publication": 3, "author": 2,
                      "publication_author": 3}
    publications = read(out, "publication")
    assert publications[0]["title"] == 'On H2O, "quoted".'
    assert publications[2]["year"] == ""
    assert publications[2]["venue_id"] == ""
    assert [a["name"] for a in read(out, "author")] == [
        "Jürgen Example", "Wei Wang 0001"]
    assert [(r["publication_id"], r["author_id"], r["author_order"])
            for r in read(out, "publication_author")] == [
        ("1", "1", "1"), ("1", "2", "2"), ("2", "2", "1")]


# Check that `limit` stops the parser after that many publications.
def test_limit(xml_path, tmp_path):
    assert parse(xml_path, tmp_path / "csv", limit=1)["publication"] == 1
