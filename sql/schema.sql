-- DBLP relational schema (SQLite).
-- Unique constraints and extra indexes are added after loading.
-- Foreign keys are checked after loading.

DROP TABLE IF EXISTS publication_author;
DROP TABLE IF EXISTS publication;
DROP TABLE IF EXISTS author;
DROP TABLE IF EXISTS venue;

CREATE TABLE venue (
    id    integer PRIMARY KEY,
    name  text NOT NULL,
    kind  text NOT NULL CHECK (kind IN ('journal', 'conference', 'book'))
);

CREATE TABLE publication (
    id        integer PRIMARY KEY,
    dblp_key  text NOT NULL,
    type      text NOT NULL,
    title     text,
    year      smallint,
    venue_id  integer REFERENCES venue (id),
    pages     text,
    volume    text,
    number    text,
    ee        text              -- electronic edition: link or DOI
);

CREATE TABLE author (
    id    integer PRIMARY KEY,
    name  text NOT NULL         -- keeps DBLP suffixes, e.g. "Wei Wang 0001"
);

CREATE TABLE publication_author (
    publication_id  integer NOT NULL REFERENCES publication (id),
    author_id       integer NOT NULL REFERENCES author (id),
    author_order    smallint NOT NULL,
    PRIMARY KEY (publication_id, author_order)
);
