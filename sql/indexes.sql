-- Run after loading. Building an index once at the end avoids updating it for
-- every inserted row.

-- Unique indexes: these also confirm that there are no duplicate rows.
CREATE UNIQUE INDEX publication_dblp_key ON publication (dblp_key);
CREATE UNIQUE INDEX author_name ON author (name);
CREATE UNIQUE INDEX venue_name_kind ON venue (name, kind);

-- Speed up grouping and sorting by year, and grouping by venue.
CREATE INDEX publication_year ON publication (year);
CREATE INDEX publication_venue ON publication (venue_id);

-- Find an author's publications. publication_id is included so that counting
-- them does not need to read the table.
CREATE INDEX publication_author_author
    ON publication_author (author_id, publication_id);

-- Collect statistics that help SQLite choose how to run each query.
ANALYZE;
