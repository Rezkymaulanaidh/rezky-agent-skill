"""Unit tests for scripts/validate.py."""

from __future__ import annotations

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


def make_minimal_repo(tmp: Path) -> Path:
    """Create a minimal valid skill repo inside `tmp/rezky-agent-skill`."""
    repo = tmp / "rezky-agent-skill"
    (repo / "assets").mkdir(parents=True)
    (repo / "LICENSE").write_text(FULL_LICENSE, encoding="utf-8")
    (repo / "README.md").write_text(
        "Rubric: 0-3 and gate 12/15. Scorecard: assets/scorecard.md.\n", encoding="utf-8"
    )
    (repo / "assets" / "scorecard.md").write_text(
        "# Scorecard\n0-3\n12/15\n\n## Hard fails (mirror of SKILL.md section 7)\n\n"
        "- [ ] Fail one\n- [ ] Fail two\n",
        encoding="utf-8",
    )
    (repo / "SKILL.md").write_text(
        "---\nname: rezky-agent-skill\ndescription: Valid test skill.\n---\n\n"
        "## 5. Phase 3\n\nLabel V/S/A/U.\n\n"
        "## 7. Phase 5\n\nScore 0-3, gate 12/15.\n\n"
        "Hard fails, independent of score:\n\n"
        "- Fail one\n- Fail two\n\n"
        "Hard mode spot-checks three claims.\n\n"
        "## 9. Composing\n\nHand off to humanizer and karpathy-guidelines.\n",
        encoding="utf-8",
    )
    return repo


class ValidateTests(unittest.TestCase):
    def test_actual_repository_passes(self) -> None:
        self.assertEqual(validate.validate_repo(ROOT), [])

    def test_missing_required_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "README.md").unlink()
            errors = validate.validate_repo(repo)
            self.assertTrue(any("missing required file: README.md" in e for e in errors))

    def test_custom_license_header_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "LICENSE").write_text("Custom summary\n", encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("LICENSE:" in e for e in errors))

    def test_folder_name_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            renamed = Path(tmp) / "other-name"
            shutil.move(str(repo), str(renamed))
            errors = validate.validate_repo(renamed)
            self.assertTrue(any("does not match folder" in e for e in errors))

    def test_broken_link_and_section_ref_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "README.md").write_text(
                "0-3 12/15 `references/missing.md` SKILL.md section 99\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(repo)
            self.assertTrue(any("broken path reference" in e for e in errors))
            self.assertTrue(any("missing SKILL.md section 99" in e for e in errors))

    def test_hard_fail_parity_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "assets" / "scorecard.md").write_text(
                "0-3\n12/15\n- [ ] Only one\n", encoding="utf-8"
            )
            errors = validate.validate_repo(repo)
            self.assertTrue(any("hard-fail parity mismatch" in e for e in errors))

    def test_minimal_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            self.assertEqual(validate.validate_repo(repo), [])

    def test_one_line_license_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "LICENSE").write_text("MIT License\n", encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("missing required MIT text" in e for e in errors))
            self.assertTrue(any("Copyright" in e for e in errors))

    def test_license_without_copyright_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            text = FULL_LICENSE.replace("Copyright (c) 2026 Test Holder", "")
            (repo / "LICENSE").write_text(text, encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("Copyright" in e for e in errors))

    def test_example_with_temp_locator_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "examples").mkdir()
            (repo / "examples" / "bad.md").write_text(
                "Locator: /tmp/ras-test.py\n" + CONTRACT, encoding="utf-8"
            )
            errors = validate.validate_repo(repo)
            self.assertTrue(any("temp path" in e for e in errors))

    def test_example_missing_contract_block_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "examples").mkdir()
            (repo / "examples" / "short.md").write_text(
                "Assumptions: a\nVerification: b\n", encoding="utf-8"
            )
            errors = validate.validate_repo(repo)
            self.assertTrue(any("'Limitations:'" in e for e in errors))
            self.assertTrue(any("'Next check:'" in e for e in errors))

    def test_skill_over_size_budget_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            filler = "x" * validate.SKILL_SIZE_LIMIT
            with (repo / "SKILL.md").open("a", encoding="utf-8") as handle:
                handle.write(filler)
            errors = validate.validate_repo(repo)
            self.assertTrue(any("exceeds the" in e and "budget" in e for e in errors))

    def test_long_description_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            long_desc = "d" * (validate.DESCRIPTION_MAX + 1)
            (repo / "SKILL.md").write_text(
                f"---\nname: rezky-agent-skill\ndescription: {long_desc}\n---\n\n"
                "## 7. Phase 5\n\nScore 0-3, gate 12/15.\n\n"
                "Hard fails, independent of score:\n\n"
                "- Fail one\n- Fail two\n\n"
                "Hard mode spot-checks three claims.\n\n"
                "humanizer karpathy-guidelines\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(repo)
            self.assertTrue(any("description is" in e and "budget" in e for e in errors))

    def test_missing_interop_handoff_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            text = (repo / "SKILL.md").read_text(encoding="utf-8").replace("humanizer", "x")
            (repo / "SKILL.md").write_text(text, encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("'humanizer' handoff" in e for e in errors))

    def test_orphan_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "references").mkdir()
            (repo / "references" / "unused.md").write_text("# Unused\n", encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("orphan reference" in e and "unused.md" in e for e in errors))

    def test_invalid_evals_json_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "evals").mkdir()
            (repo / "evals" / "cases.json").write_text("{not json", encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("invalid JSON" in e for e in errors))

    def test_eval_case_missing_key_or_readme_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = make_minimal_repo(Path(tmp))
            (repo / "evals").mkdir()
            (repo / "evals" / "cases.json").write_text(
                '{"cases": [{"id": "case-a", "prompt": "p"}]}', encoding="utf-8"
            )
            (repo / "evals" / "README.md").write_text("No cases listed.\n", encoding="utf-8")
            errors = validate.validate_repo(repo)
            self.assertTrue(any("missing" in e and "case-a" in e for e in errors))
            self.assertTrue(any("not listed" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
