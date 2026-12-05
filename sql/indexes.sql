-- Run after loading.
CREATE UNIQUE INDEX publication_dblp_key ON publication (dblp_key);
CREATE UNIQUE INDEX author_name ON author (name);
CREATE UNIQUE INDEX venue_name_kind ON venue (name, kind);
CREATE INDEX publication_year ON publication (year);
CREATE INDEX publication_venue ON publication (venue_id);
CREATE INDEX publication_author_author
    ON publication_author (author_id, publication_id);
ANALYZE;
