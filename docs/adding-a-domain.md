# Adding a domain

A domain module teaches the skill what good work looks like in one field. Add one when the field has craft rules that the generic loop cannot infer: a required structure, a standard the field audits against, or a failure mode that looks fine to a generalist.

Do not add a module for a format. DOCX, PPTX, XLSX, and PDF are in `references/artifacts.md`. Do not add one for a process that spans fields; citation auditing lives in `references/academic/citations.md`.

## Where it goes

| Question | Answer | Location |
| --- | --- | --- |
| Is it a subject with its own standards? | Domain | `references/domains/` + `NAME.md` |
| Is it a step in academic work? | Academic submodule | `references/academic/` + `NAME.md` |
| Is it an output format? | Artifact | `references/artifacts.md` |
| Is it about sources, safety, or iteration? | Core reference | `references/` + `NAME.md` |

One module per subject. If a module needs a second subject to make sense, it is probably two modules or a section in an existing one.

## Required shape

The validator checks these; they are not suggestions.

- Headings numbered `## 1.` through `## N.` with no gaps.
- A section titled `## ... Failure modes` (the heading must contain the words).
- A section titled `## ... Delivery checks`.
- At least 1500 bytes. Below that, the module is a note, not a module.
- The file is named by full path in `SKILL.md` §6 and in `README.md`, or the coverage check reports it as orphaned.

## The content spine

Write to this order. Drop a section only when the field genuinely has nothing to say there, and say why in one line.

1. **The decision this module protects.** What goes wrong when a generalist does this work? One paragraph, concrete.
2. **Structure or standard.** The shape the field expects, with the name of the standard when one exists (IMRaD, PRISMA, STRIDE, three-statement model).
3. **Evidence rules.** What counts as proof here, and what does not. If it differs from `references/evidence.md`, say which wins.
4. **Craft minimums.** Testable requirements, not adjectives. "Every table has units in the header" beats "be precise".
5. **Failure modes.** What reviewers reject, in a table: symptom, cause, fix.
6. **Delivery checks.** A short list a verifier can run without domain expertise.
7. **Handoffs.** Which other modules apply, and in what order.

## Rules that keep modules useful

- One decision per section. If a section needs two headings, split it.
- Name the authority. "APA 7" is checkable; "proper citation" is not.
- Prefer a number or a named test over an adverb. Replace "sufficient sample" with "report n and the test used".
- Do not restate `references/evidence.md`. Link to it and add only the field-specific delta.
- Do not copy text from a source you cannot license. Ideas are fine; sentences are not. This repo is MIT, so CC BY-NC material must be rewritten.
- Keep the examples short. One good and one bad example per failure mode is enough.

## Register the module

1. Add a row to the table in `SKILL.md` §6 with the trigger, the file path, and the precedence group.
2. Add the path to the domain list in `README.md`.
3. Add at least two eval cases in `evals/cases.json`: one that should use the module, one that should not.
4. List the new case IDs in `evals/README.md`.
5. Run the checks:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
python3 scripts/eval_run.py --check
```

6. Bump the minor version in `VERSION`, add a `CHANGELOG.md` entry, and update `.claude-plugin/marketplace.json`.

## Template

```markdown
# <Domain>

One sentence: the decision this module protects.

## 1. What goes wrong

A concrete failure a generalist makes here.

## 2. Structure

The expected shape, with the standard named.

## 3. Evidence

What counts as proof. Delta from references/evidence.md only.

## 4. Craft minimums

- Testable requirement.
- Testable requirement.

## 5. Failure modes

| Symptom | Cause | Fix |
| --- | --- | --- |
|  |  |  |

## 6. Delivery checks

- [ ] Check a verifier can run.
- [ ] Check a verifier can run.
```

## Checklist

- [ ] The module answers a decision, not a topic.
- [ ] Every minimum is testable by someone outside the field.
- [ ] Failure modes name the fix, not just the problem.
- [ ] No sentence is copied from an unlicensed source.
- [ ] Registered in `SKILL.md` §6, `README.md`, and the eval suite.
- [ ] Validator, tests, and eval check pass.
- [ ] Version and changelog updated.
