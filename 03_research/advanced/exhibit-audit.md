# Exhibit audit — figures and tables before reading or review

**Owner:** `03_research` (method reference; not a fine id).

**Source:** the inventory, contact-sheet and explicit-status pattern is adapted from
[Sunrich-HT/figure-extractor](https://github.com/Sunrich-HT/figure-extractor) (MIT, reviewed
2026-12-24). This note installs no tool and adds no dependency. In a spot check the reviewed
extractor missed figures whose caption was split from its label (for example a bare `FIGURE 1`
line) and figures whose caption opened with a panel letter (`Figure 1 (a)`), so the crosswalk
below is required. Treat the extractor's output as an aid, never as the complete exhibit list.

## When to use

- Reading an OA full text for evidence extraction, when an important fact sits in a figure or table.
- Reviewing another paper supplied as PDF or HTML, before writing comments on its figures or tables.
- Any task where a missing or mis-cropped exhibit would change the reading of the paper.

## QA contract

- Inventory every exhibit: figures, tables, algorithms, schemes, listings, boxes and charts. Do not
  pre-filter to the ones that look important.
- Keep detected, suspect, failed and missing separate. An exhibit absent from the extractor output is
  a gap, not a pass.
- Status is a QA flag, not a judgement of the paper or the science.
- Extracted images are reading aids. Do not add them to the library or manuscript, and do not reuse
  published images without permission.

## Inventory

One row per exhibit: `label | kind | page | caption | body mentions | status | notes`.

- `label` is the paper's own identity, including any prefix (for example Supplementary Figure 2,
  Figure B.1, Table S3).
- `body mentions` records where and how often the body cites the exhibit. The count is a
  reading-priority signal, not an importance verdict.
- `status` is `ok`, `suspect` or `failed`. Add a `missing` row when a caption or a body-cited
  exhibit has no inventory entry.
- If a suggested tier is used, A = repeatedly cited, B = less cited, C = not cited. Use it to order
  reading only.

## Steps

1. Build the caption list from the paper text, not only from an image export or embedded-image
   list. Include tables and supplementary exhibits. Search the full text for each exhibit label
   and for the places where the body mentions it.
2. Locate each caption and its exhibit. For a PDF, render the page and crop from the caption; do not
   trust embedded-image extraction alone, because a figure can combine vector art, labels, legends
   and raster fragments. For HTML, use the original figure asset or a page render. Keep each crop
   inside its column and its caption window; pull in panels and legends; stop at prose or another
   caption. A figure split across columns or pages needs a note and, where possible, parts.
3. Set the status. Mark `suspect` when the crop includes adjacent prose or another exhibit, cuts a
   panel or legend, or the caption ownership is unclear. Mark `failed` when no confident region can
   be set; never present a failed crop as the exhibit. Add `missing` for any gap left after the
   crosswalk.
4. When the set has more than a few exhibits, make one contact sheet with a labelled thumbnail per
   item and inspect it. Cross-check the inventory against the body text: every cited exhibit must
   have a row. Missing items are not guaranteed to appear as `failed`; the crosswalk catches them.
5. Use the audit only for reading or review. For evidence, cite the paper, the page or section, and
   the figure or table; do not copy the image into the manuscript, library or slides.

## Cautions

- Caption parsers can reject valid styles. A bare label block, a caption split across text blocks,
  or a caption that opens with a panel letter can all be dropped. A manual caption list is
  mandatory.
- A missing exhibit may be silent: extraction output can list only what it found, with no `failed`
  entry for what it missed. Compare the caption list and body citations, not only the status column.
- Do not infer a paper's quality from an extraction status. `suspect` and `failed` say how the
  reading aid was produced, not what the study found.
- Copyright and permission apply. Extracted images are for reading and review; do not reuse them in
  a manuscript, slide, or public post.
