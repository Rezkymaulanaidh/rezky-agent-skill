# Citations

For any deliverable with references. The craft minimum: every citation resolves, and every citation supports the sentence it is attached to.

## 1. Pick one style

| Style | Common field | In-text |
|---|---|---|
| APA 7 | social sciences, education, psychology | (Author, 2024) |
| IEEE | engineering, computer science | [1] |
| MLA 9 | literature, arts | (Author 42) |
| Chicago 17 | history, some humanities | footnote or author-date |
| Vancouver | medicine, health | superscript or (1) |
| Bluebook | law | footnote |

The venue or campus rule wins. Do not mix styles in one document; convert the whole list, not the entries you noticed.

Pin the CSL style version when you automate formatting. A style update can change italics and punctuation across the bibliography.

## 2. Metadata

Collect before writing:

- Authors, in the order printed.
- Year of publication, not the year you accessed it.
- Title and subtitle, in sentence case or title case as the style requires.
- Venue, volume, issue, pages.
- DOI, if any. A DOI is the durable locator; a URL is the fallback.
- For a book: edition, publisher, place if the style requires it.
- For a chapter: editors, book title, page range.
- For a dataset: version, repository, access date.
- For a standard: number, title, edition, date.
- For a statute: jurisdiction, section, year.

Missing metadata is a reason to find the source, not to invent a field. Never fabricate a page range, volume, issue, or DOI.

## 3. Tooling

- **Zotero** (or a comparable manager) stores the item once and exports the style. Use the browser connector, then check the imported metadata; connectors misread authors and dates.
- **BibTeX** entries need a stable key and the fields the style uses. A `.bib` with `author = {et al.}` is broken.
- **CSL JSON** is the portable middle format. Export from the manager, do not hand-edit the rendered bibliography.
- Keep the library and the `.bib`/CSL export in the project, or record the version and the export date.
- A citation manager does not verify that the source supports the claim. That check is yours.

## 4. Audit procedure

For every cited work that carries a material claim:

1. Resolve the DOI or URL. Follow redirects to the publisher or repository.
2. Confirm authors, year, title, venue, volume, pages against the landing page.
3. Open the cited passage. Read the sentence before and after it.
4. Ask: does this passage support my sentence, or a weaker/different one?
5. Check retraction, correction, and expression of concern.
6. Check that the work is the original, not a later summary.
7. Record the locator: page, section, figure, table, or paragraph.

For a quote: verbatim, page, and no meaning-changing ellipsis.

## 5. Both directions

- **Text to list:** every in-text citation has an entry.
- **List to text:** every entry is cited at least once.
- **Number to order:** IEEE and Vancouver numbering follows first appearance, not alphabetical order.
- **Year to claim:** an author-date citation's year matches the entry.
- **Name to spelling:** diacritics and particles are consistent (`van der Berg`, not `Berg`).

Run the check mechanically where possible: extract `\cite{}` keys and compare with the `.bib`; parse the reference list and compare with the in-text patterns.

## 6. Common errors

| Error | Example | Fix |
|---|---|---|
| Citation does not support | A paper on correlation cited for causation | Reword or replace |
| Secondary citation | "Smith, cited in Jones" | Find Smith |
| Wrong year | Online-first vs issue year | Use the version you read |
| Missing page | A direct quote with no page | Add it or paraphrase |
| Predatory venue | No index, no peer review | Verify the venue |
| Retracted source | Still cited as settled | Replace and disclose |
| Over-citation | Five sources for one uncontested fact | One primary |
| Under-citation | A specific claim with no source | Add or label A |
| Broken DOI | Resolves to a different article | Correct or drop |
| Inconsistent style | APA and IEEE in one list | Convert all |

## 7. Output

A citation audit table:

| Claim | Citation | Resolves? | Supports? | Locator | Action |
|---|---|---|---|---|---|

End with the count: citations checked, unresolvable, unsupported, and corrected. The contract's Verification block names the count.
