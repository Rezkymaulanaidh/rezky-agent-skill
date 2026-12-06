"""Unit tests for scripts/validate.py."""

from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402


FULL_LICENSE = (
    f"{validate.CANONICAL_LICENSE_PREFIX}\n\nCopyright (c) 2026 Test Holder\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy.\n\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.\n'
)
CONTRACT = "Assumptions: a\nVerification: b\nLimitations: c\nNext check: d\n"
FENCED = f"```text\n{CONTRACT}```\n"
DIMENSIONS = ("Accuracy", "Completeness", "Domain craft", "Structure", "Traceability")


def skill_md(desc: str = "Valid test skill.", fails: tuple[str, ...] = ("Fail one", "Fail two"),
             fail_label: str = "Hard fails", headings: tuple[int, ...] = tuple(range(1, 10)),
             name: str = "rezky-agent-skill") -> str:
    """Build a valid SKILL.md with sections 1..9, a rubric table, and hard fails."""
    rows = "\n".join(f"| {d} | a | b | c | d |" for d in DIMENSIONS)
    bullets = "\n".join(f"- {f}." for f in fails)
    parts = [f"---\nname: {name}\ndescription: {desc}\n---\n"]
    for n in headings:
        parts.append(f"## {n}. Part\n")
        if n == 7:
            parts.append(
                "Score 0-3, gate at least `12/15`.\n\n"
                f"| Dimension | 0 | 1 | 2 | 3 |\n|---|---|---|---|---|\n{rows}\n\n"
                f"{fail_label}, independent of score. Any one blocks completion:\n\n{bullets}\n\n"
                "Hard mode spot-checks three claims. No subagent: the audit is self-assessed.\n"
            )
        elif n == 6:
            parts.append("Domains stack; regulated and security outrank technical modules.\n")
        elif n == 1:
            parts.append("**Skip** does not run. **Advisory** scores. **Hard** gates.\n")
        elif n == 2:
            parts.append("Scorecard: `assets/scorecard.md`.\n")
        elif n == 9:
            parts.append(
                "Hand off to humanizer and karpathy-guidelines. A taste or design skill "
                "owns aesthetics. The narrower skill wins; taste cannot overrule a hard fail.\n"
            )
        else:
            parts.append("Text.\n")
    return "\n".join(parts)


def scorecard_md(fails: tuple[str, ...] = ("Fail one", "Fail two"), dims: tuple[str, ...] = DIMENSIONS) -> str:
    rows = "\n".join(f"| {d} | | | |" for d in dims)
    boxes = "\n".join(f"- [ ] {f}" for f in fails)
    return (
        "# Scorecard\n\n0-3 scale, gate 12/15.\n\n"
        f"| Dimension | Score | Evidence | Note |\n|---|---|---|---|\n{rows}\n\n"
        f"## Hard fails (identical to SKILL.md section 7)\n\n{boxes}\n"
    )


def make_minimal_repo(tmp: Path) -> Path:
    """Create a minimal valid skill repo inside `tmp/rezky-agent-skill`."""
    repo = tmp / "rezky-agent-skill"
    (repo / "assets").mkdir(parents=True)
    (repo / "LICENSE").write_text(FULL_LICENSE, encoding="utf-8")
    (repo / "README.md").write_text(
        "Modes: skip, advisory, hard.\nRubric: 0-3 and gate 12/15. "
        "Scorecard: `assets/scorecard.md`.\n",
        encoding="utf-8",
    )
    (repo / "assets" / "scorecard.md").write_text(scorecard_md(), encoding="utf-8")
    (repo / "SKILL.md").write_text(skill_md(), encoding="utf-8")
    return repo


class Base(unittest.TestCase):
    def repo(self) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return make_minimal_repo(Path(tmp.name))

    def errors(self, repo: Path) -> list[str]:
        return validate.validate_repo(repo)

    def assertError(self, repo: Path, *needles: str) -> None:
        errs = self.errors(repo)
        self.assertTrue(
            any(all(n in e for n in needles) for e in errs), f"{needles} not in {errs}"
        )

    def write(self, repo: Path, rel: str, text: str) -> None:
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


class CoreTests(Base):
    def test_actual_repository_passes(self) -> None:
        self.assertEqual(validate.validate_repo(ROOT), [])

    def test_minimal_repo_passes(self) -> None:
        self.assertEqual(self.errors(self.repo()), [])

    def test_missing_required_file_fails(self) -> None:
        repo = self.repo()
        (repo / "README.md").unlink()
        self.assertError(repo, "missing required file: README.md")

    def test_folder_name_mismatch_fails_with_hint(self) -> None:
        repo = self.repo()
        renamed = repo.parent / "rezky-agent-skill-main"
        shutil.move(str(repo), str(renamed))
        self.assertError(renamed, "does not match folder", "rename")

    def test_broken_link_and_section_ref_fail(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "0-3 12/15 `references/missing.md` SKILL.md section 99\n")
        self.assertError(repo, "broken path reference")
        self.assertError(repo, "missing SKILL.md section 99")

    def test_skill_over_size_budget_fails(self) -> None:
        repo = self.repo()
        with (repo / "SKILL.md").open("a", encoding="utf-8") as handle:
            handle.write("x" * validate.SKILL_SIZE_LIMIT)
        self.assertError(repo, "exceeds the", "budget")

    def test_long_description_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "SKILL.md", skill_md(desc="d" * (validate.DESCRIPTION_MAX + 1)))
        self.assertError(repo, "description is", "budget")

    def test_missing_interop_handoff_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8").replace("humanizer", "x")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "'humanizer' handoff")

    def test_interop_without_conflict_rule_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace("The narrower skill wins", "Everyone wins")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "section 9", "narrower")

    def test_missing_domain_precedence_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace("outrank", "rank below")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "section 6", "outrank")

    def test_missing_verifier_fallback_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace("self-assessed", "graded")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "section 7", "self-assessed")

    def test_cross_file_section_ref_is_not_a_skill_section(self) -> None:
        repo = self.repo()
        self.write(repo, "references/evidence.md", "# Evidence\n\n## 42. Paywalls\n\nText.\n")
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace("Text.\n", "See `references/evidence.md` section 42.\n", 1)
        self.write(repo, "SKILL.md", text)
        self.assertEqual(self.errors(repo), [])

    def test_removed_run_mode_fails(self) -> None:
        repo = self.repo()
        with (repo / "README.md").open("a", encoding="utf-8") as handle:
            handle.write("A borderline task runs in light mode.\n")
        self.assertError(repo, "removed run mode")

    def test_missing_run_mode_in_section_one_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace("**Advisory** scores.", "Scores are optional.")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "section 1", "'advisory'")

    def test_frontmatter_closing_with_trailing_space_fails(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8")
        text = text.replace(
            "description: Valid test skill.\n---\n", "description: Valid test skill.\n--- \n"
        )
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "not closed with '---'")

    def test_directory_link_fails(self) -> None:
        repo = self.repo()
        (repo / "docs").mkdir()
        (repo / "docs" / "x.md").write_text("x", encoding="utf-8")
        with (repo / "README.md").open("a", encoding="utf-8") as handle:
            handle.write("See [docs](docs).\n")
        self.assertError(repo, "broken markdown link")

    def test_link_escaping_repo_fails(self) -> None:
        repo = self.repo()
        (repo.parent / "outside.md").write_text("x", encoding="utf-8")
        with (repo / "README.md").open("a", encoding="utf-8") as handle:
            handle.write("See [outside](../outside.md).\n")
        self.assertError(repo, "escapes the repository")


class LicenseTests(Base):
    def test_custom_license_header_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "LICENSE", "Custom summary\n")
        self.assertError(repo, "LICENSE:")

    def test_one_line_license_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "LICENSE", "MIT License\n")
        self.assertError(repo, "missing required MIT text")
        self.assertError(repo, "Copyright")

    def test_license_without_copyright_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "LICENSE", FULL_LICENSE.replace("Copyright (c) 2026 Test Holder", ""))
        self.assertError(repo, "Copyright")


class FrontmatterTests(Base):
    def test_closing_delimiter_must_be_exactly_three_dashes(self) -> None:
        for bad in ("---\nname: a\n----\nbody\n", "---\nname: a\n--- foo\nbody\n"):
            with self.assertRaises(ValueError):
                validate.split_frontmatter(bad)

    def test_empty_frontmatter_splits_and_reports_missing_name(self) -> None:
        self.assertEqual(validate.split_frontmatter("---\n---\nbody\n"), ("", "body\n"))
        repo = self.repo()
        self.write(repo, "SKILL.md", "---\n---\n\n## 1. A\n")
        self.assertError(repo, "missing 'name'")

    def test_crlf_frontmatter_splits(self) -> None:
        block, body = validate.split_frontmatter("---\r\nname: a\r\n---\r\nbody\r\n")
        self.assertEqual(block.strip(), "name: a")
        self.assertTrue(body.startswith("body"))

    def test_quotes_and_inline_comments_are_stripped(self) -> None:
        parse = validate.parse_frontmatter
        self.assertEqual(parse('name: "foo"')["name"], "foo")
        self.assertEqual(parse("name: 'foo'")["name"], "foo")
        self.assertEqual(parse("name: foo # note")["name"], "foo")
        self.assertEqual(parse('name: "a # b"')["name"], "a # b")

    def test_folded_description_still_parses(self) -> None:
        meta = validate.parse_frontmatter("name: x\ndescription: >-\n  one\n  two\n")
        self.assertEqual(meta["description"], "one two")

    def test_quoted_name_passes_validation(self) -> None:
        repo = self.repo()
        text = skill_md(name='"rezky-agent-skill"')
        self.write(repo, "SKILL.md", text)
        self.assertEqual(self.errors(repo), [])


class LinkTests(Base):
    def test_titled_and_parenthesised_links_extracted(self) -> None:
        self.assertEqual(validate.markdown_targets('[x](a.md "title")'), ["a.md"])
        self.assertEqual(validate.markdown_targets("[x](a(b).md)"), ["a(b).md"])
        self.assertEqual(validate.markdown_targets("[x](<a b.md>)"), ["a b.md"])

    def test_titled_link_to_existing_file_passes(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", '0-3 12/15 [s](SKILL.md "the skill")\n')
        self.assertEqual(self.errors(repo), [])

    def test_reference_style_link_is_checked(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "0-3 12/15 [x][r]\n\n[r]: missing/target.md\n")
        self.assertError(repo, "broken markdown link")

    def test_markdown_links_are_relative_to_their_file(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/x.md", "[root](../SKILL.md) [bad](SKILL.md)\n" + FENCED)
        errs = self.errors(repo)
        self.assertTrue(any("broken markdown link (SKILL.md)" in e for e in errs), errs)
        self.assertFalse(any("(../SKILL.md)" in e for e in errs), errs)

    def test_root_relative_link_resolves_from_repo_root(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/x.md", "[root](/SKILL.md)\n" + FENCED)
        self.assertEqual(self.errors(repo), [])

    def test_paths_inside_code_fences_are_ignored(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "0-3 12/15\n\n```\n`ghost.md` [x](ghost.md)\n```\n")
        self.assertEqual(self.errors(repo), [])
        self.write(repo, "README.md", "0-3 12/15 `ghost.md`\n")
        self.assertError(repo, "broken path reference `ghost.md`")

    def test_links_inside_inline_code_are_ignored(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "0-3 12/15 write `[x](ghost.md)` in markdown\n")
        self.assertEqual(self.errors(repo), [])

    def test_user_file_names_are_not_flagged_but_repo_paths_are(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "0-3 12/15 pin `environment.yml`, `requirements.txt`, `package.json`\n")
        self.assertEqual(self.errors(repo), [])
        self.write(repo, "README.md", "0-3 12/15 see `docs/ghost.json` and `docs/ghost.yml`\n")
        self.assertError(repo, "docs/ghost.json")
        self.assertError(repo, "docs/ghost.yml")

    def test_non_utf8_file_reports_error_instead_of_crashing(self) -> None:
        repo = self.repo()
        (repo / "README.md").write_bytes(b"0-3 12/15 \xff\xfe")
        self.assertError(repo, "README.md", "UTF-8")


class ParityTests(Base):
    def test_hard_fail_count_mismatch_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "assets/scorecard.md", scorecard_md(fails=("Only one",)))
        self.assertError(repo, "hard-fail parity mismatch")

    def test_hard_fail_wording_drift_fails_even_with_equal_count(self) -> None:
        repo = self.repo()
        self.write(repo, "assets/scorecard.md", scorecard_md(fails=("Fail one", "Fail 2")))
        self.assertError(repo, "hard-fail parity mismatch", "Fail 2")

    def test_hard_fail_label_rename_is_still_parsed(self) -> None:
        repo = self.repo()
        self.write(repo, "SKILL.md", skill_md(fail_label="Hard failures"))
        self.assertEqual(self.errors(repo), [])

    def test_missing_hard_fail_block_is_reported_clearly(self) -> None:
        repo = self.repo()
        text = (repo / "SKILL.md").read_text(encoding="utf-8").replace("Hard fails", "Blockers")
        self.write(repo, "SKILL.md", text)
        self.assertError(repo, "no hard-fail list found in SKILL.md")

    def test_gate_number_drift_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "README.md", "Rubric 0-3, gate 10/15.\n")
        self.assertError(repo, "gate", "12", "10")

    def test_dimension_names_are_checked_in_both_files(self) -> None:
        repo = self.repo()
        self.write(repo, "assets/scorecard.md", scorecard_md(dims=DIMENSIONS[:-1]))
        self.assertError(repo, "scorecard.md", "Traceability")
        repo2 = self.repo()
        text = (repo2 / "SKILL.md").read_text(encoding="utf-8").replace("| Structure |", "| Layout |")
        self.write(repo2, "SKILL.md", text)
        self.assertError(repo2, "SKILL.md", "Structure")

    def test_heading_sequence_must_be_consecutive_and_unique(self) -> None:
        repo = self.repo()
        self.write(repo, "SKILL.md", skill_md(headings=(1, 2, 3, 4, 5, 6, 7, 9)))
        self.assertError(repo, "heading", "sequence")
        self.write(repo, "SKILL.md", skill_md(headings=(1, 2, 3, 4, 5, 6, 7, 7, 8, 9)))
        self.assertError(repo, "heading", "sequence")


class OrphanTests(Base):
    def test_orphan_reference_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "references/unused.md", "# Unused\n")
        self.assertError(repo, "orphan reference", "unused.md")

    def test_basename_mention_does_not_satisfy_orphan_check(self) -> None:
        repo = self.repo()
        self.write(repo, "references/unused.md", "# Unused\n")
        self.write(repo, "README.md", "0-3 12/15 mentions unused.md in passing\n")
        self.assertError(repo, "orphan reference", "unused.md")

    def test_full_path_mention_satisfies_orphan_check(self) -> None:
        repo = self.repo()
        self.write(repo, "references/used.md", "# Used\n")
        self.write(repo, "README.md", "0-3 12/15 see `references/used.md`\n")
        self.assertEqual(self.errors(repo), [])


class ExampleTests(Base):
    def test_example_with_temp_locator_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/bad.md", "Locator: /tmp/ras-test.py\n\n" + FENCED)
        self.assertError(repo, "temp path")

    def test_temp_path_pattern_boundaries(self) -> None:
        for text, hit in (("/tmp/x", True), ("%TEMP%\\x", True), ("src/tmp/x", False), ("a.tmp/x", False)):
            self.assertEqual(bool(validate.TEMP_PATH_RE.search(text)), hit, text)

    def test_contract_labels_in_prose_do_not_count(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/prose.md", CONTRACT)
        self.assertError(repo, "prose.md", "fenced")

    def test_missing_contract_label_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/short.md", "```text\nAssumptions: a\nVerification: b\n```\n")
        self.assertError(repo, "'Limitations:'")
        self.assertError(repo, "'Next check:'")

    def test_contract_labels_out_of_order_fail(self) -> None:
        repo = self.repo()
        shuffled = "Verification: b\nAssumptions: a\nLimitations: c\nNext check: d\n"
        self.write(repo, "examples/order.md", f"```text\n{shuffled}```\n")
        self.assertError(repo, "order.md", "order")

    def test_text_after_contract_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/tail.md", FENCED + "\nAn afterthought.\n")
        self.assertError(repo, "tail.md", "end")

    def test_valid_example_passes(self) -> None:
        repo = self.repo()
        self.write(repo, "examples/ok.md", "Intro.\n\n" + FENCED)
        self.assertEqual(self.errors(repo), [])


class EvalTests(Base):
    def cases(self, repo: Path, body: str, listed: str = "`a`") -> None:
        self.write(repo, "evals/cases.json", body)
        self.write(repo, "evals/README.md", f"Cases: {listed}\n")

    def good(self, mode: str = "hard") -> str:
        return ('{"cases": [{"id": "a", "prompt": "p", "expected_mode": "%s", '
                '"must_do": ["x"], "must_not_do": ["y"]}]}' % mode)

    def test_invalid_evals_json_fails(self) -> None:
        repo = self.repo()
        self.write(repo, "evals/cases.json", "{not json")
        self.assertError(repo, "invalid JSON")

    def test_missing_key_or_readme_entry_fails(self) -> None:
        repo = self.repo()
        self.cases(repo, '{"cases": [{"id": "case-a", "prompt": "p"}]}', listed="none")
        self.assertError(repo, "missing", "case-a")
        self.assertError(repo, "not listed")

    def test_all_run_modes_are_accepted(self) -> None:
        for mode in ("skip", "advisory", "hard"):
            repo = self.repo()
            self.cases(repo, self.good(mode))
            self.assertEqual(self.errors(repo), [], mode)

    def test_unknown_mode_fails(self) -> None:
        repo = self.repo()
        self.cases(repo, self.good("standard"))
        self.assertError(repo, "expected_mode", "standard")

    def test_empty_or_non_list_expectations_fail(self) -> None:
        repo = self.repo()
        body = ('{"cases": [{"id": "a", "prompt": "p", "expected_mode": "hard", '
                '"must_do": [], "must_not_do": "no"}]}')
        self.cases(repo, body)
        self.assertError(repo, "must_do")
        self.assertError(repo, "must_not_do")


class MainTests(Base):
    def run_main(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = validate.main(list(argv))
        return code, out.getvalue()

    def test_root_argument_validates_another_directory(self) -> None:
        repo = self.repo()
        code, out = self.run_main("--root", str(repo))
        self.assertEqual(code, 0, out)
        (repo / "LICENSE").unlink()
        code, out = self.run_main("--root", str(repo))
        self.assertEqual(code, 1)
        self.assertIn("missing required file: LICENSE", out)


if __name__ == "__main__":
    unittest.main()
