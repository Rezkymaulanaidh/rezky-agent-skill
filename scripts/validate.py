#!/usr/bin/env python3
"""Validate the skill package: license, frontmatter, naming, links, parity, examples, and evals."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED = ["SKILL.md", "README.md", "LICENSE"]
CANONICAL_LICENSE_PREFIX = "MIT License"
SKILL_SIZE_LIMIT = 10_752
DESCRIPTION_MAX = 600
INTEROP_SKILLS = ("humanizer", "karpathy-guidelines")
LICENSE_PHRASES = (
    "Permission is hereby granted, free of charge",
    "THE SOFTWARE IS PROVIDED \"AS IS\"",
)
COPYRIGHT_RE = re.compile(r"Copyright \(c\) \d{4}\s+\S")
CONTRACT_BLOCKS = ("Assumptions:", "Verification:", "Limitations:", "Next check:")
EVAL_KEYS = {"id", "prompt", "expected_mode", "must_do", "must_not_do"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BACKTICK_PATH_RE = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|py|yml|yaml))`")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FM_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
SKILL_HEADING_RE = re.compile(r"^##\s+(\d+)\.\s+", re.MULTILINE)
SKILL_SECTION_REF_RE = re.compile(r"SKILL\.md section (\d+)")
SELF_SECTION_REF_RE = re.compile(r"\bsection (\d+)\b")


def split_frontmatter(text: str) -> tuple[str, str]:
    """Split YAML frontmatter and markdown body from SKILL.md."""
    if not text.startswith("---\n"):
        raise ValueError("must start with '---' on line 1")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed with '---'")
    return text[4:end], text[end + 4 :]


def parse_frontmatter(block: str) -> dict[str, str]:
    """Parse simple key/value and folded scalar fields from YAML frontmatter."""
    data: dict[str, str] = {}
    key: str | None = None
    buffer: list[str] = []

    for line in block.splitlines():
        match = FM_RE.match(line)
        if match and not line.startswith((" ", "\t")):
            if key is not None:
                data[key] = " ".join(buffer).strip()
            key = match.group(1)
            value = match.group(2)
            buffer = [] if value in {">", ">-", "|", "|-"} else [value]
        elif key is not None:
            buffer.append(line.strip())

    if key is not None:
        data[key] = " ".join(buffer).strip()
    return data


def check_license(root: Path, errors: list[str]) -> None:
    """Verify LICENSE is a complete MIT text: header, grant, warranty disclaimer, copyright."""
    path = root / "LICENSE"
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    first_line = text.splitlines()[0:1]
    if not first_line or first_line[0].strip() != CANONICAL_LICENSE_PREFIX:
        errors.append(
            f"LICENSE: line 1 must start with '{CANONICAL_LICENSE_PREFIX}' for standard SPDX detection"
        )
    for phrase in LICENSE_PHRASES:
        if phrase not in text:
            errors.append(f"LICENSE: missing required MIT text: {phrase!r}")
    if not COPYRIGHT_RE.search(text):
        errors.append("LICENSE: missing a 'Copyright (c) <year> <holder>' line")


def check_skill(root: Path, errors: list[str]) -> tuple[str | None, dict[str, str]]:
    """Validate SKILL.md frontmatter and return (body, metadata) if readable."""
    path = root / "SKILL.md"
    if not path.is_file():
        return None, {}

    try:
        block, body = split_frontmatter(path.read_text(encoding="utf-8"))
        meta = parse_frontmatter(block)
    except ValueError as exc:
        errors.append(f"SKILL.md: {exc}")
        return None, {}

    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append("SKILL.md: missing 'name'")
    elif not NAME_RE.fullmatch(name):
        errors.append(
            f"SKILL.md: name '{name}' must use lowercase letters, digits, and single hyphens"
        )
    elif len(name) > 64:
        errors.append(f"SKILL.md: name is {len(name)} characters, maximum is 64")
    elif name != root.name:
        errors.append(f"SKILL.md: name '{name}' does not match folder '{root.name}'")

    if not description:
        errors.append("SKILL.md: missing 'description'")
    elif not 1 <= len(description) <= 1024:
        errors.append(
            f"SKILL.md: description is {len(description)} characters, allowed range is 1-1024"
        )

    if not body.strip():
        errors.append("SKILL.md: body is empty")

    return body, meta


def check_links(root: Path, errors: list[str]) -> None:
    """Verify backticked repo paths and markdown file links resolve cleanly."""
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")

        for target in BACKTICK_PATH_RE.findall(text):
            if target.startswith(("http", "/")) or "*" in target:
                continue
            rel_ok = (path.parent / target).resolve().is_file()
            root_ok = (root / target).resolve().is_file()
            if not (rel_ok or root_ok):
                errors.append(f"{path.relative_to(root)}: broken path reference `{target}`")

        for target in MD_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            file_part = target.split("#")[0]
            if file_part and not (path.parent / file_part).resolve().exists():
                errors.append(f"{path.relative_to(root)}: broken markdown link ({target})")


def check_parity(root: Path, skill_body: str | None, errors: list[str]) -> None:
    """Check cross-file section references, rubric scale, and hard-fail parity."""
    if skill_body is None:
        return

    sections = set(SKILL_HEADING_RE.findall(skill_body))
    for sec in SELF_SECTION_REF_RE.findall(skill_body):
        if sec not in sections:
            errors.append(f"SKILL.md: references missing section {sec}")

    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for sec in SKILL_SECTION_REF_RE.findall(text):
            if sec not in sections:
                errors.append(
                    f"{path.relative_to(root)}: references missing SKILL.md section {sec}"
                )

    for rel in ("SKILL.md", "README.md", "assets/scorecard.md"):
        fpath = root / rel
        if not fpath.is_file():
            continue
        content = fpath.read_text(encoding="utf-8")
        if "0-3" not in content or "12/15" not in content:
            errors.append(f"{rel}: expected 0-3 rubric scale and 12/15 gate")

    scorecard_path = root / "assets/scorecard.md"
    if scorecard_path.is_file():
        scorecard_text = scorecard_path.read_text(encoding="utf-8")
        scorecard_fails = len(re.findall(r"^- \[ \] ", scorecard_text, re.MULTILINE))
        hard_fail_block = re.search(
            r"Hard fails, independent of score.*?\n\n(.*?)\n\nHard mode",
            skill_body,
            re.DOTALL,
        )
        skill_fails = (
            len(re.findall(r"^- ", hard_fail_block.group(1), re.MULTILINE))
            if hard_fail_block
            else 0
        )
        if scorecard_fails == 0 or scorecard_fails != skill_fails:
            errors.append(
                f"hard-fail parity mismatch: SKILL.md has {skill_fails}, scorecard.md has {scorecard_fails}"
            )


def check_efficiency(root: Path, skill_body: str | None, meta: dict[str, str], errors: list[str]) -> None:
    """Keep the always-loaded parts small and the cross-skill handoff present."""
    path = root / "SKILL.md"
    if path.is_file():
        size = path.stat().st_size
        if size > SKILL_SIZE_LIMIT:
            errors.append(
                f"SKILL.md: {size} bytes exceeds the {SKILL_SIZE_LIMIT}-byte budget; "
                "move detail into references/ instead of growing the entry point"
            )

    description = meta.get("description", "")
    if len(description) > DESCRIPTION_MAX:
        errors.append(
            f"SKILL.md: description is {len(description)} characters, budget is {DESCRIPTION_MAX}"
        )

    if skill_body is None:
        return
    for skill in INTEROP_SKILLS:
        if skill not in skill_body:
            errors.append(f"SKILL.md: missing the '{skill}' handoff (section 9)")

    index = ""
    for name in ("SKILL.md", "README.md"):
        path = root / name
        if path.is_file():
            index += path.read_text(encoding="utf-8")
    for folder in ("references", "assets"):
        for ref in sorted((root / folder).rglob("*.md")):
            rel = ref.relative_to(root).as_posix()
            if rel not in index and ref.name not in index:
                errors.append(f"{rel}: orphan reference, not named in SKILL.md or README.md")


def check_examples(root: Path, errors: list[str]) -> None:
    """Examples must end with the 4-block contract and must not cite temp paths as evidence."""
    for path in sorted((root / "examples").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(root)
        for block in CONTRACT_BLOCKS:
            if block not in text:
                errors.append(f"{rel}: output contract is missing '{block}'")
        if re.search(r"(?<![\w.])/tmp/|%TEMP%", text):
            errors.append(f"{rel}: temp path used as a locator; cite a durable one")


def check_evals(root: Path, errors: list[str]) -> None:
    """cases.json must parse, have unique ids and required keys, and match evals/README.md."""
    path = root / "evals" / "cases.json"
    if not path.is_file():
        return
    try:
        cases = json.loads(path.read_text(encoding="utf-8")).get("cases", [])
    except (ValueError, AttributeError) as exc:
        errors.append(f"evals/cases.json: invalid JSON ({exc})")
        return
    ids = [c.get("id") for c in cases if isinstance(c, dict)]
    if len(ids) != len(cases) or len(set(ids)) != len(ids):
        errors.append("evals/cases.json: cases must be objects with unique ids")
    for case in cases:
        missing = EVAL_KEYS - set(case) if isinstance(case, dict) else EVAL_KEYS
        if missing:
            errors.append(f"evals/cases.json: case {case.get('id') if isinstance(case, dict) else case!r} missing {sorted(missing)}")
    readme = root / "evals" / "README.md"
    if readme.is_file():
        listed = readme.read_text(encoding="utf-8")
        for cid in ids:
            if cid and f"`{cid}`" not in listed:
                errors.append(f"evals/README.md: case `{cid}` is not listed")


def validate_repo(root: Path) -> list[str]:
    """Run all validation checks against `root` and return any error strings."""
    errors: list[str] = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"missing required file: {name}")

    check_license(root, errors)
    skill_body, skill_meta = check_skill(root, errors)
    check_links(root, errors)
    check_parity(root, skill_body, errors)
    check_efficiency(root, skill_body, skill_meta, errors)
    check_examples(root, errors)
    check_evals(root, errors)
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate_repo(root)
    if errors:
        for error in errors:
            print(f"error: {error}")
        return 1

    print(
        f"ok: {root.name} passed license, frontmatter, naming, link, parity, example, and eval checks"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
