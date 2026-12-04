# To-Do

**Final deadline:** Friday, December 4, 2026, 11:59 PM

## Done

- [x] Initialize the project (git repo, `.gitignore`, README, docs)
- [x] Set up the approach ([approach.md](approach.md))

## Remarks

- **December 4, 2026:** Because of the tight deadline, we could not go to campus. Approval is automatic in this case, so we are proceeding with this project (DBLP XML to relational database).

## Today: Friday, December 4, 2026

- [ ] Project discussion with project mate
- [x] Develop v1 (parser, schema, loader)
- [ ] Collaborate with project mate (branches, code review)
- [x] Test v1 (parser tests, row counts, example queries)
- [ ] Write the paper (ACM template)
- [ ] Final review of code and paper together
- [ ] **Submit by 11:59 PM**

## Tasks for Sumaia (due December 4)

Work on a separate branch, so the history shows your changes.

**Setup**

1. Clone the repo and run `pip install -r requirements.txt`.
2. Download `dblp.xml.gz` and `dblp.dtd` into `data/` ([references.md](references.md)).
3. Run `python3 -m pytest tests`.
4. Load a sample: `python3 src/load_db.py data/dblp.xml.gz --limit 100000`. The full load needs about 4 GB for the database, plus the 1.1 GB download.

**Tasks**

- [ ] Review the loader, indexes and queries (`src/load_db.py`, `sql/`)
- [ ] Spot-check some papers in the database against dblp.org
- [ ] Check duplicate author names (with and without DBLP numbers) and note the findings
- [ ] Write the report sections: loading, validation, results, timing ([report/results.md](report/results.md))
- [ ] Write your part of the contribution section

---

[← Back to README](README.md)
