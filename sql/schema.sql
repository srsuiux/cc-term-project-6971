-- DBLP relational schema (SQLite).
-- Unique constraints and extra indexes are added after loading (indexes.sql).
-- Foreign keys are checked after loading.

-- Remove old tables so that a reload starts empty.
-- The linking table goes first because it refers to the others.
DROP TABLE IF EXISTS publication_author;
DROP TABLE IF EXISTS publication;
DROP TABLE IF EXISTS author;
DROP TABLE IF EXISTS venue;

-- Where work is published: a journal, a conference or a book.
CREATE TABLE venue (
    id    integer PRIMARY KEY,
    name  text NOT NULL,
    kind  text NOT NULL CHECK (kind IN ('journal', 'conference', 'book'))
);

-- One row for each DBLP record: article, conference paper, thesis and so on.
-- venue_id is empty for records that have no venue.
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

-- One row for each distinct author name.
CREATE TABLE author (
    id    integer PRIMARY KEY,
    name  text NOT NULL         -- keeps DBLP suffixes, e.g. "Wei Wang 0001"
);

-- Links publications and authors (many-to-many).
-- author_order keeps the position of the author on the publication.
CREATE TABLE publication_author (
    publication_id  integer NOT NULL REFERENCES publication (id),
    author_id       integer NOT NULL REFERENCES author (id),
    author_order    smallint NOT NULL,
    PRIMARY KEY (publication_id, author_order)
);
