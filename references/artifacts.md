# Artifacts

Pipelines for file deliverables. Load this when the output is a DOCX, PDF, PPTX, XLSX, HTML, LaTeX, or Markdown file. The rule that covers all of them: **a file is done when it has been reopened in its target application and the content survives the round trip.**

Verify every command and library call against the version installed in the workspace. The commands below are patterns, not a substitute for `--help` on this machine.

## 1. Principles

- **One source of truth.** Write the content in Markdown, LaTeX, a script, or a workbook; generate the artifact from it. Do not hand-edit the binary and the source separately.
- **Deterministic build.** One command produces the file from a clean checkout. Pin the tool version in the README or the script.
- **Reopen check.** Convert to a neutral view (text, image, CSV) and inspect it. File size and "no error" are not proof.
- **Content check.** The generated file contains the same numbers and claims as the source. Run a diff, not a glance.
- **No hidden state.** Fonts, templates, macros, and external images are either bundled or declared.
- **Accessibility by default.** Reading order, alt text, table headers, and contrast are part of done.

## 2. Toolchain

| Format | Common tools | Neutral check |
|---|---|---|
| DOCX | pandoc with a reference doc, python-docx, LibreOffice | `pandoc out.docx -t plain`, reopen in Word/LibreOffice |
| PDF | LibreOffice, LaTeX, WeasyPrint, browser print | `pdfinfo`, `pdftotext`, `pdftoppm` |
| PPTX | python-pptx, Marp/reveal export, LibreOffice | render slides to images, read the notes |
| XLSX | openpyxl, LibreOffice, a formula library | reopen, recalculate, export each sheet to CSV |
| HTML | hand-written or a static generator | open in a browser, check the network panel |
| LaTeX | latexmk, tectonic | read the `.log`, check references and overfull boxes |
| Markdown | direct | render with the target engine, check tables and anchors |

## 3. DOCX

Build:

```bash
pandoc source.md -o out.docx --reference-doc=template.docx
```

- Use a reference doc for styles; do not format each paragraph by hand.
- Headings map to real heading styles, not bold text. This drives the table of contents and the accessibility tree.
- Tables get a header row and repeated header on page breaks.
- Figures get captions and alt text.
- Page numbers, margins, and the citation style come from the template, not from improvisation.

Check:

```bash
pandoc out.docx -t plain | head -40
soffice --headless --convert-to pdf out.docx
```

Open the PDF: page breaks, orphan headings, table widths, and font substitution show up there. Check the DOCX in the word processor for comments, tracked changes, and fields that did not update. A `.docx` with a broken relationship opens as an empty file; if that happens, rebuild rather than patch.

## 4. PDF

- Prefer generating from the source format, not printing a screenshot.
- Embed fonts or use a standard set; a missing font changes line breaks and page count.
- Selectable text, not an image of text. Run `pdftotext` and confirm the words are there.
- Check metadata: title, author, language. Strip what should not ship.
- Check links and bookmarks resolve.
- Check page size (A4 vs Letter) against the requirement.

```bash
pdfinfo out.pdf
pdftotext -layout out.pdf - | sed -n '1,60p'
pdftoppm -png -r 80 -f 1 -l 3 out.pdf page
```

Open the rendered pages. Text extraction catches missing glyphs; the images catch overlap and clipping.

## 5. PPTX

- One idea per slide, headline states the claim, detail in speaker notes.
- Build from a script or a Markdown deck so the text is diffable.
- Use the layout placeholders; a text box pasted on top of a placeholder breaks editing and accessibility.
- Charts are native chart objects when the audience may edit them; an image is acceptable only when the source data is not needed.
- Notes carry the detail and the source line.
- Check the deck at projection size, not at 100% zoom.

Check:

```bash
soffice --headless --convert-to pdf deck.pptx
pdftoppm -png -r 60 deck.pdf slide
```

Read the slide images in order and read only the headlines: they should tell the argument. Then open the PPTX and confirm the notes, alt text, and reading order. A deck that only looks right as a PDF may still be broken for the presenter.

## 6. XLSX

- Separate inputs, calculations, and outputs on visible sheets. Inputs are the only hardcoded numbers.
- One formula pattern per column; fill down rather than retype.
- Named ranges for inputs that other sheets use.
- No merged cells in data ranges; they break sorting and formulas.
- Totals point at explicit ranges, never at a whole column with text in it.
- Guard division by zero, text-that-looks-numeric, and blank rows.
- Freeze panes and set column widths for the reader.

Check by reopening and recalculating, then exporting values:

```bash
soffice --headless --convert-to csv --outdir build/check model.xlsx
```

- Recompute the headline by a second method (a hand calculation or a pivot) and compare.
- Confirm the row count and the control total.
- Spot-check five rows against the source.
- Check hidden rows, hidden sheets, and stale filters.
- If the file contains formulas, confirm the target application has recalculated; a cached value can be wrong after an edit.

## 7. HTML

- Self-contained is the default: inline CSS, local fonts or a declared fallback, no remote tracker.
- Semantic elements: `header`, `nav`, `main`, `section`, `table` with `th`, `figure` with `figcaption`.
- Responsive at 360 px and at projection width; test both.
- Print stylesheet if the page will be printed to PDF.
- Every image has `alt`; every form control has a label.
- Links open where the reader expects; no `target=_blank` without a reason.

Check in a browser with the network panel open: no request you did not intend. Disable JavaScript and confirm the content still reads if the page claims to be static.

## 8. LaTeX

```bash
latexmk -pdf -interaction=nonstopmode main.tex
```

- Read the log for undefined references, missing citations, and overfull boxes.
- Run the bibliography pass until it is stable (latexmk handles it).
- Pin the engine and the packages in the README.
- Do not ship the auxiliary files unless the user asked for the source bundle.
- Check the PDF with `pdftotext` and by eye; a compiled PDF can still have a broken table.

## 9. Markdown

- One H1, a logical heading order, no skipped levels.
- Tables render in the target engine; pipes inside cells are escaped.
- Relative links resolve from the file's location.
- Code fences carry a language when the target highlights.
- Footnotes and reference links are supported by the target; if not, use inline links.

Round-trip through the target renderer before delivery. GitHub, a static site generator, and a PDF pipeline each break different things.

## 10. Cross-format consistency

When one deliverable ships in several formats:

- Generate all of them from the same source in the same run.
- Compare the key numbers, titles, dates, and author lists across formats.
- The PDF is the reading copy; the DOCX is the editing copy; the Markdown is the source. Say which is authoritative.
- A change to one is a change to all. Rebuild, do not patch.

## 11. Accessibility

- Alt text describes the point of the image, not the pixels.
- Tables have header rows and a caption.
- Color is not the only carrier of meaning; contrast meets the target (4.5:1 for body text).
- Reading order matches the visual order.
- Fonts are legible at the intended size; no text in images when text will do.
- The document has a language tag.

## 12. Failure modes

| Failure | Symptom | Guard |
|---|---|---|
| Font substitution | Page count or line breaks change | Embed or declare fonts |
| Broken relationship | DOCX opens empty | Rebuild from source |
| Image-only PDF | Text cannot be selected | OCR or regenerate |
| Clipped slide | Text runs past the box | Render and inspect |
| Cached formula | XLSX shows a stale total | Recalculate and compare |
| External asset | HTML breaks offline | Inline or bundle |
| Missing package | LaTeX build fails on another machine | Pin and document |
| Hidden sheet | A number in the deliverable is not visible to the reader | Inspect all sheets |
| Macro dependency | File opens with a warning | Remove macros or declare them |
| Wrong page size | Print is cropped | Set the page size explicitly |

## 13. Delivery checks

- [ ] Built from a clean checkout with one command.
- [ ] Reopened in the target application.
- [ ] Neutral-view check (text, image, CSV) matches the source.
- [ ] Key numbers and titles identical across formats.
- [ ] No leftover scratch, lock, or auxiliary file in the deliverable.
- [ ] Metadata, comments, and tracked changes reviewed.
- [ ] Accessibility checks passed.
- [ ] The contract names the authoritative format.
