# Schema

SQLite database, defined in [sql/schema.sql](../sql/schema.sql).

## ER diagram

```mermaid
erDiagram
    venue |o--o{ publication : "appears in"
    publication ||--o{ publication_author : has
    author ||--o{ publication_author : writes

    venue {
        integer id PK
        text name
        text kind
    }
    publication {
        integer id PK
        text dblp_key
        text type
        text title
        smallint year
        integer venue_id FK
        text pages
        text volume
        text number
        text ee
    }
    author {
        integer id PK
        text name
    }
    publication_author {
        integer publication_id PK, FK
        integer author_id FK
        smallint author_order PK
    }
```

## Tables

| Table | Rows | Holds |
|---|---|---|
| `publication` | 8,885,362 | One row per DBLP record |
| `author` | 4,363,300 | One row per distinct author name |
| `publication_author` | 30,718,928 | Which author wrote which publication, in order |
| `venue` | 20,569 | Journals (2,084), conferences (16,171), books (2,314) |

## Mapping from XML

| XML | Database |
|---|---|
| Record tag (`article`, `book`, ...) | `publication.type` |
| `key` attribute | `publication.dblp_key` |
| `title`, `year`, `pages`, `volume`, `number`, `ee` | Columns of the same name (first value if repeated) |
| `journal` of an article | `venue`, kind `journal` |
| `booktitle` of an inproceedings or proceedings | `venue`, kind `conference` |
| `booktitle` of an incollection | `venue`, kind `book` |
| `author` elements | `author` and `publication_author` |

## Design choices

- Authors and publications are many-to-many, so `publication_author` links them.
- A venue is identified by name and kind together.
- Indexes ([sql/indexes.sql](../sql/indexes.sql)) are created after loading: unique indexes on publication key, author name and venue, plus indexes on year, venue and author.
- Foreign keys are checked after loading.

---

[← Back to README](../README.md)
