# XML Structure

How the data looks before it is loaded. For how it looks afterwards, see [schema.md](schema.md).

## Files

| File | Purpose |
|---|---|
| `dblp.xml.gz` | All records, in one compressed XML file (ISO-8859-1) |
| `dblp.dtd` | Defines the allowed elements and special characters such as `&uuml;` (ü) |

## Overall shape

All records sit directly under one root element, `dblp`, one after another:

```text
dblp
├── article          key, mdate
│   ├── author       (repeats)
│   ├── title
│   ├── year
│   ├── journal
│   └── ...
├── inproceedings    key, mdate
│   └── ...
└── ... millions more records
```

## Record types

`article`, `inproceedings`, `proceedings`, `book`, `incollection`, `phdthesis`, `mastersthesis`, `www`, `person`, `data`

The loader reads the first seven. The rest are skipped.

## Fields

A record can contain these fields, in any order:

`author`, `editor`, `title`, `booktitle`, `pages`, `year`, `address`, `journal`, `volume`, `number`, `month`, `url`, `ee`, `cdrom`, `cite`, `publisher`, `note`, `crossref`, `isbn`, `series`, `school`, `chapter`, `publnr`, `stream`, `rel`

Fields can be missing or repeated.

## Examples

### Journal article

```xml
<article mdate="2023-03-24" key="journals/cacm/Codd70">
  <author>E. F. Codd</author>
  <title>A Relational Model of Data for Large Shared Data Banks.</title>
  <pages>377-387</pages>
  <year>1970</year>
  <volume>13</volume>
  <journal>Commun. ACM</journal>
  <number>6</number>
  <url>db/journals/cacm/cacm13.html#Codd70</url>
  <ee>https://doi.org/10.1145/362384.362685</ee>
  <ee>https://www.wikidata.org/entity/Q32061744</ee>
  <cdrom>CACMs1/CACM13/P377.pdf</cdrom>
  <cite>...</cite>
  <!-- more cite elements -->
</article>
```

### Conference paper

```xml
<inproceedings mdate="2021-02-02" key="conf/osdi/DeanG04">
  <author>Jeffrey Dean</author>
  <author>Sanjay Ghemawat</author>
  <title>MapReduce: Simplified Data Processing on Large Clusters.</title>
  <pages>137-150</pages>
  <year>2004</year>
  <crossref>conf/osdi/2004</crossref>
  <booktitle>OSDI</booktitle>
  <ee type="oa">http://www.usenix.org/events/osdi04/tech/dean.html</ee>
  <url>db/conf/osdi/osdi2004.html#DeanG04</url>
</inproceedings>
```

## What is kept

| Kept | Not kept |
|---|---|
| `key`, record type | `mdate` and other attributes |
| `author`, `title`, `year`, `pages`, `volume`, `number` | `editor`, `url`, `cite`, `crossref`, `publisher`, `isbn` and other fields |
| `ee` (first one only) | Further `ee` values |
| `journal` or `booktitle`, as the venue | |

---

[← Back to README](../README.md)
