import csv
import gzip
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from parse_dblp import parse  # noqa: E402

DTD = """<!ELEMENT dblp ANY>
<!ENTITY uuml "&#252;">
"""

XML = """<?xml version="1.0" encoding="ISO-8859-1"?>
<!DOCTYPE dblp SYSTEM "dblp.dtd">
<dblp>
<article key="journals/x/1">
  <author>J&uuml;rgen Example</author><author>Wei Wang 0001</author>
  <title>On H<sub>2</sub>O, "quoted".</title>
  <journal>J. Tests</journal><year>2020</year><volume>1</volume>
</article>
<www key="homepages/x"><author>Home Page Only</author><title>Home Page</title></www>
<inproceedings key="conf/x/2">
  <author>Wei Wang 0001</author>
  <title>Second.</title><booktitle>TestConf</booktitle><year>2021</year>
</inproceedings>
<phdthesis key="phd/x/3"><title>No author, no venue.</title></phdthesis>
</dblp>
"""


def read(directory, table):
    with open(directory / f"{table}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture(params=["dblp.xml", "dblp.xml.gz"])
def xml_path(tmp_path, request):
    (tmp_path / "dblp.dtd").write_text(DTD, encoding="ascii")
    path = tmp_path / request.param
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wb") as f:
        f.write(XML.encode("ascii"))
    return path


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


def test_limit(xml_path, tmp_path):
    assert parse(xml_path, tmp_path / "csv", limit=1)["publication"] == 1
