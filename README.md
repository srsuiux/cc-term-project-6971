# DBLP XML to Relational Database

| | |
|---|---|
| **Course** | Cloud Computing and Big Data |
| **Topic** | Big Data Pre-processing (DBLP) |
| **Student** | Sundar Raj Sharma |
| **Deadline** | Friday, December 4, 2026, 11:59 PM |

## Overview

[DBLP](https://dblp.org/) lists computer science research papers, but publishes its data as one large XML file, which is hard to search or analyze. This project parses that file into relational tables that can be queried with plain SQL.

The project requirements are to:

1. **Download** the DBLP XML dataset.
2. **Design** a relational database that can hold DBLP data.
3. **Implement** a parser in Python that loads the XML data into a relational database such as MySQL, PostgreSQL, SQLite, or Hive.

## Approach

- **Python 3** with `lxml.iterparse` to stream the XML, so the whole file is never held in memory. The parser loads `dblp.dtd` to handle special characters.
- **SQLite** through the built-in `sqlite3` module, with batched inserts.
- Indexes are created after loading, then foreign keys are checked.
- **pytest** for tests.

### Schema ([sql/schema.sql](sql/schema.sql))

| Table | Columns |
|---|---|
| `publication` | id, dblp_key, type, title, year, venue_id, pages, volume, number, ee |
| `author` | id, name |
| `publication_author` | publication_id, author_id, author_order |
| `venue` | id, name, kind (journal, conference, book) |

DBLP's numeric suffixes on duplicate author names (such as `Wei Wang 0001`) are kept.

## How to run

Download `dblp.xml.gz` and `dblp.dtd` from <https://dblp.uni-trier.de/xml/> into `data/`, then:

```bash
pip install -r requirements.txt
python3 -m pytest tests
python3 src/load_db.py data/dblp.xml.gz
python3 src/run_queries.py
```

To try a sample, give it its own database file:

```bash
python3 src/load_db.py data/dblp.xml.gz --db data/sample.db --limit 100000
python3 src/run_queries.py --db data/sample.db
```

**Warning:** loading drops and rebuilds the tables. Without `--db`, it replaces the full database.

The full load writes `data/dblp.db` (about 4 GB). To export CSV files instead, run `python3 src/parse_dblp.py data/dblp.xml.gz --out data/csv`.

## Documents

| File | Description |
|---|---|
| [docs/xml.md](docs/xml.md) | XML structure before loading |
| [docs/data.md](docs/data.md) | Data source, record types, missing values, authors |
| [docs/schema.md](docs/schema.md) | ER diagram, tables, XML-to-database mapping |
| [docs/report.md](docs/report.md) | Sample report: method, results, query timings |
| [report/results.md](report/results.md) | Row counts, validation, full query timings |
| [paper/cc-term-project.pdf](paper/cc-term-project.pdf) | Final report (PDF) |
| [paper/cc-term-project.tex](paper/cc-term-project.tex) | Final report (LaTeX source) |
| [paper/sample-paper.tex](paper/sample-paper.tex) | Sample paper (LaTeX) |

## References

- [How can I download the whole dblp dataset?](https://dblp.org/faq/How+can+I+download+the+whole+dblp+dataset.html) (DBLP FAQ)
- [DBLP XML documentation](https://dblp.org/xml/docu/dblpxml.pdf) (structure of the XML file, PDF)
- [DBLP XML requirements](https://dblp.org/xml/docu/dblpxmlreq.pdf) (requirements and record types, PDF)
- [DBLP XML download](https://dblp.uni-trier.de/xml/) (`dblp.xml.gz` and `dblp.dtd`)
