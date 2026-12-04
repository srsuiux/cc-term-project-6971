# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Commit rule

Whenever you add a feature, process, or task, stage it and commit it right away. Don't wait to be asked.

- One commit per logical change, with a short message saying what was done.
- Stage the files belonging to that change by name.
- Never commit secrets (`.env`) or DBLP data and generated files (see `.gitignore`).
- This rule covers committing only. Push when asked.

## Project

Term project for Cloud Computing and Big Data (MCIS, Youngstown State University): parse the DBLP XML dataset into a relational database. Team: Sundar Raj Sharma and Sumaia Islam.

**Final deadline:** Friday, December 4, 2026, 11:59 PM.

Built so far: schema, parser, SQLite loader, indexes, example queries and tests. Full-load results are in `report/results.md`.

- Test: `python3 -m pytest tests`
- Load: `python3 src/load_db.py data/dblp.xml.gz` (writes `data/dblp.db`, about 3.9 GB)
- Query: `python3 src/run_queries.py`
- Parse: `python3 src/parse_dblp.py data/dblp.xml.gz --out data/csv` (`dblp.dtd` must be in `data/`; `--limit N` for a sample)

## Documents

- [README.md](README.md): overview and index of documents
- [approach.md](approach.md): tech stack, schema draft, steps, work split, planned layout
- [project-selection.md](project-selection.md): project requirements
- [references.md](references.md): DBLP documentation and download links
- [team.md](team.md): team members
- [todo.md](todo.md): tasks and deadlines; keep it up to date as work is finished

## Technical decisions

- Python 3, with `lxml.iterparse` to stream the XML; never load the whole file into memory.
- The parser must load `dblp.dtd`, or it fails on special characters.
- Parser writes CSV in batches; SQLite loads it with batched inserts through the built-in `sqlite3` module.
- Create indexes after loading, not before; check foreign keys after loading.
- Keep DBLP's numeric suffixes on duplicate author names (e.g. `Wei Wang 0001`).
- Test with `pytest`, on a small slice of the data first.
- The final report uses the ACM template and states each member's contribution.

## Planned layout

Source in `src/`, SQL in `sql/`, tests in `tests/`, report in `report/`, dependencies in `requirements.txt`.

## Docs style

Documents other than `README.md` end with a `[← Back to README](README.md)` footer.

---

[← Back to README](README.md)
