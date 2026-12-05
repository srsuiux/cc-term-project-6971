"""Draw the ER diagram used in the report (writes er-diagram.pdf here)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})

ROW, HEAD, WIDTH = 0.30, 0.40, 2.5

# Table name -> (left, top, columns as (name, key marker)).
TABLES = {
    "venue": (0.0, 4.2, [("id", "PK"), ("name", ""), ("kind", "")]),
    "publication": (3.7, 4.2, [
        ("id", "PK"), ("dblp_key", ""), ("type", ""), ("title", ""),
        ("year", ""), ("venue_id", "FK"), ("pages", ""), ("volume", ""),
        ("number", ""), ("ee", "")]),
    "publication_author": (7.4, 4.2, [
        ("publication_id", "PK, FK"), ("author_id", "FK"),
        ("author_order", "PK")]),
    "author": (7.4, 1.9, [("id", "PK"), ("name", "")]),
}


# Draw one table as a titled box with a line per column.
def draw_table(ax, name, left, top, columns):
    height = HEAD + ROW * len(columns)
    ax.add_patch(Rectangle((left, top - HEAD), WIDTH, HEAD,
                           facecolor="#d9e2ec", edgecolor="black", lw=0.8))
    ax.add_patch(Rectangle((left, top - height), WIDTH, height,
                           fill=False, edgecolor="black", lw=0.8))
    ax.text(left + WIDTH / 2, top - HEAD / 2, name, ha="center",
            va="center", fontsize=8, fontweight="bold")
    for i, (column, key) in enumerate(columns):
        y = top - HEAD - ROW * (i + 0.5)
        ax.text(left + 0.1, y, column, va="center", fontsize=7)
        ax.text(left + WIDTH - 0.1, y, key, va="center", ha="right",
                fontsize=6, color="#555555")


# Draw a one-to-many link: "1" at the first point, "N" at the last.
def link(ax, points, one_offset, many_offset):
    xs, ys = zip(*points)
    ax.plot(xs, ys, color="black", lw=0.8)
    for (x, y), (dx, dy), label in ((points[0], one_offset, "1"),
                                    (points[-1], many_offset, "N")):
        ax.text(x + dx, y + dy, label, fontsize=7, ha="center", va="center")


# Return the height of the given column's line in a table.
def row_y(table, index):
    return TABLES[table][1] - HEAD - ROW * (index + 0.5)


fig, ax = plt.subplots(figsize=(7.0, 2.65))
for table, (left, top, columns) in TABLES.items():
    draw_table(ax, table, left, top, columns)

# venue.id -> publication.venue_id
link(ax, [(2.5, row_y("venue", 0)), (3.1, row_y("venue", 0)),
          (3.1, row_y("publication", 5)), (3.7, row_y("publication", 5))],
     (0.15, 0.14), (-0.15, 0.14))
# publication.id -> publication_author.publication_id
link(ax, [(6.2, row_y("publication", 0)),
          (7.4, row_y("publication_author", 0))],
     (0.15, 0.14), (-0.15, 0.14))
# author.id -> publication_author.author_id
link(ax, [(7.4, row_y("author", 0)), (6.9, row_y("author", 0)),
          (6.9, row_y("publication_author", 1)),
          (7.4, row_y("publication_author", 1))],
     (-0.15, 0.14), (-0.15, 0.14))

ax.set_xlim(-0.05, 9.95)
ax.set_ylim(0.7, 4.25)
ax.axis("off")
fig.savefig(Path(__file__).with_name("er-diagram.pdf"), bbox_inches="tight",
            pad_inches=0.02, metadata={"CreationDate": None})
fig.savefig(Path(__file__).with_name("er-diagram.png"), bbox_inches="tight",
            pad_inches=0.02, dpi=300)
