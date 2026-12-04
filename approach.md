# Our Approach: DBLP XML to a Relational Database

**Course:** Cloud Computing and Big Data
**Instructor:** Prof. Feng "George" Yu
**Topic:** Big Data Pre-processing (DBLP)
**Team:** Sumaia Islam and Sundar Raj Sharma

## What we are doing

DBLP is a well-known site that lists computer science papers, but its data is shared as one very large XML file. That's hard to search or analyze. Our goal is to turn it into proper relational tables (papers, authors, venues) so it can be queried with plain SQL.

## Tech we will use

- **Python 3** for the parser and loader
- **lxml** (`iterparse`) to read the XML as a stream, so we never load the whole file into memory
- **SQLite** as the database (no server to set up)
- Python's built-in **`sqlite3`** with batched inserts for bulk loading
- **pytest** for small tests on the parser
- **GitHub** for code, report, and history (shared with the instructor)
- **ACM template** for the final report

Everything runs on a normal laptop. We don't need a cluster or cloud machines for this.

## How we plan to solve it

1. **Get the data.** Download `dblp.xml.gz` and `dblp.dtd` from the DBLP site. Read the DBLP XML docs to understand the record types (article, inproceedings, proceedings, book, incollection, phdthesis, mastersthesis) and their fields.
2. **Design the schema.** First draft:
   - `publication` (id, dblp key, type, title, year, venue, pages, volume, number, link/DOI)
   - `author` (id, name)
   - `publication_author` (publication, author, author order). This is the many-to-many link, since one paper has many authors and one author has many papers.
   - `venue` (id, name, kind: journal or conference)
   
   We will draw an ER diagram for the report. The schema may change a bit once we see the real data.
3. **Write the parser.** Stream through the XML one record at a time, pull out the fields, and write them to CSV files in batches. The DBLP file uses a DTD for special characters (accented names, etc.), so the parser has to load it. We'll test on a small slice of the file first.
4. **Load into SQLite.** Bulk-load the CSVs with batched inserts. We'll create indexes after loading, because that's much faster than doing it before, and then check foreign keys.
5. **Check the data.** Compare row counts against the XML, spot-check some papers by hand, and deal with messy cases like authors who share a name. DBLP marks those with numbers (like "Wei Wang 0001"), so we'll keep that as it is.
6. **Show that it works.** Write a set of example queries:
   - top authors by number of papers
   - papers per year
   - most active venues
   - co-authors of a given author
   - title keyword search
   
   We'll time some of these before and after adding indexes (with `EXPLAIN QUERY PLAN`) to show the difference on a big table.
7. **Write the report** in the ACM template, including each member's contribution.

## How we split the work

We will design the schema together first, since everything else depends on it. After that:

| Part | Sundar | Sumaia |
|---|---|---|
| Schema and ER diagram | together | together |
| GitHub repo, README, project structure | x | |
| XML parser (stream, DTD, CSV output) | x | |
| Parser tests and sample data | x | |
| SQLite setup | | x |
| Bulk loader, indexes, constraints | | x |
| Data validation (counts, spot checks, duplicate authors) | | x |
| Example queries and timing before/after indexes | | x |
| Report: intro, data, schema, parser sections | x | |
| Report: loading, validation, results, timing sections | | x |
| Final review of each other's code and report | together | together |

We'll use separate branches and review each other's changes, so the commit history shows who did what. The report will have a short contribution section that matches it.

## Planned repo layout

```
dblp-xml-to-sql/
  README.md
  requirements.txt
  sql/
    schema.sql
    indexes.sql
    queries.sql
  src/
    parse_dblp.py
    load_db.py
  tests/
  report/
```

## Things we know could be tricky

- The XML file is several GB, so everything has to be streamed.
- The DTD must be loaded or the parser fails on special characters.
- Author names are not unique, and some records have missing or odd fields.
- Loading is slow if indexes are created too early.

---

[← Back to README](README.md)
