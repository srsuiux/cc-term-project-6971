-- Example queries. Each starts with "-- name:" so run_queries.py can find it.
-- :author and :keyword are parameters.

-- name: top_authors
SELECT a.name, COUNT(DISTINCT pa.publication_id) AS papers
FROM publication_author pa
JOIN author a ON a.id = pa.author_id
GROUP BY pa.author_id
ORDER BY papers DESC, a.name
LIMIT 10;

-- name: papers_per_year
SELECT year, COUNT(*) AS papers
FROM publication
WHERE year IS NOT NULL
GROUP BY year
ORDER BY year DESC
LIMIT 10;

-- name: top_venues
SELECT v.name, v.kind, COUNT(*) AS papers
FROM publication p
JOIN venue v ON v.id = p.venue_id
GROUP BY p.venue_id
ORDER BY papers DESC, v.name
LIMIT 10;

-- name: coauthors
SELECT other.name, COUNT(DISTINCT mine.publication_id) AS shared_papers
FROM author a
JOIN publication_author mine ON mine.author_id = a.id
JOIN publication_author theirs
  ON theirs.publication_id = mine.publication_id
 AND theirs.author_id <> a.id
JOIN author other ON other.id = theirs.author_id
WHERE a.name = :author
GROUP BY other.id
ORDER BY shared_papers DESC, other.name
LIMIT 10;

-- name: title_search
SELECT year, title
FROM publication
WHERE title LIKE '%' || :keyword || '%'
ORDER BY year DESC, title
LIMIT 10;
