"""Shared test setup: a tiny DBLP file used by all the tests."""

import gzip
import sys
from pathlib import Path

import pytest

# Let the tests import the modules in src/.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# A small stand-in for dblp.dtd with the one special character used below.
DTD = """<!ELEMENT dblp ANY>
<!ENTITY uuml "&#252;">
"""

# Three publications and one "www" record, which must be skipped.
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


# Write the sample files to a temporary folder and return the XML path.
#
# Tests that use this run twice: once with a plain file and once with a
# compressed one.
@pytest.fixture(params=["dblp.xml", "dblp.xml.gz"])
def xml_path(tmp_path, request):
    (tmp_path / "dblp.dtd").write_text(DTD, encoding="ascii")
    path = tmp_path / request.param
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "wb") as f:
        f.write(XML.encode("ascii"))
    return path
