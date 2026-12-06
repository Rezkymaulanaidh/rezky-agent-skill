#!/usr/bin/env python3
"""Validate the skill package: license, frontmatter, naming, links, parity, examples, and evals."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REQUIRED = ["SKILL.md", "README.md", "LICENSE"]
CANONICAL_LICENSE_PREFIX = "MIT License"
SKILL_SIZE_LIMIT = 10_752
DESCRIPTION_MAX = 600
INTEROP_SKILLS = ("humanizer", "karpathy-guidelines")
INTEROP_RULES = (
    ("taste or design", "a 'taste or design' skill owner"),
    ("narrower", "the conflict rule ('narrower' wins)"),
    ("hard fail", "the limit that taste cannot overrule a hard fail"),
)
SECTION_RULES = (
    (6, "outrank", "state that regulated and security rules outrank technical domains"),
    (7, "self-assessed", "state the fallback when no verifier subagent exists"),
)
LICENSE_PHRASES = (
    "Permission is hereby granted, free of charge",
    "THE SOFTWARE IS PROVIDED \"AS IS\"",
)
COPYRIGHT_RE = re.compile(r"Copyright \(c\) \d{4}\s+\S")
CONTRACT_BLOCKS = ("Assumptions:", "Verification:", "Limitations:", "Next check:")
DIMENSIONS = ("Accuracy", "Completeness", "Domain craft", "Structure", "Traceability")
RUN_MODES = {"skip", "advisory", "hard"}
STALE_MODE_RE = re.compile(r"\blight[\s-]+mode\b|\*\*Light\*\*", re.IGNORECASE)
EVAL_KEYS = {"id", "prompt", "expected_mode", "must_do", "must_not_do"}
SKIP_DIRS = {".git", ".venv", "node_modules"}

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FM_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
SKILL_HEADING_RE = re.compile(r"^##\s+(\d+)\.\s+", re.MULTILINE)
SKILL_SECTION_REF_RE = re.compile(r"SKILL\.md section (\d+)")
SELF_SECTION_REF_RE = re.compile(r"\bsection (\d+)\b")
MD_REF_IN_TEXT_RE = re.compile(r"`?([A-Za-z0-9_./-]+\.md)`?")
GATE_RE = re.compile(r"(\d+)\s*/\s*15\b")
TEMP_PATH_RE = re.compile(r"(?<![\w.])/tmp/|%TEMP%")

# Backticked paths: documents (.md, .py) are always checked; other extensions only when written
# as a repo path (with a slash), because bare names like `environment.yml` usually describe the
# user's own files, not this repository.
BACKTICK_PATH_RE = re.compile(
    r"`([A-Za-z0-9_./-]+\.(?:md|py|yml|yaml|json|toml|csv|sh|txt))`"
)
DOC_EXTS = {"md", "py"}
INLINE_LINK_RE = re.compile(
    r"\[[^\]]*\]\(\s*(?:<([^>]+)>|([^()\s]+(?:\([^()\s]*\)[^()\s]*)*))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)"
)
REF_DEF_RE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", re.MULTILINE)
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
FENCE_RE = re.compile(r"^```[^\n]*\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)


def read(path: Path, root: Path, errors: list[str]) -> str | None:
    """Read a UTF-8 file, recording an error instead of raising."""
    rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else path.name
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{rel}: not valid UTF-8")
    except OSError as exc:
        errors.append(f"{rel}: unreadable ({exc.strerror})")
    return None


def md_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if not SKIP_DIRS & set(p.parts))


def strip_code(text: str, inline: bool = False) -> str:
    """Drop fenced code blocks, and optionally inline code spans."""
    kept: list[str] = []
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        if fence is None and stripped.startswith(("```", "~~~")):
            fence = stripped[:3]
            continue
        if fence is not None:
            if stripped.startswith(fence):
                fence = None
            continue
        kept.append(line)
    result = "".join(kept)
    return re.sub(r"`[^`\n]*`", "", result) if inline else result


def markdown_targets(text: str) -> list[str]:
    """Return inline and reference-style link targets outside code."""
    text = strip_code(text, inline=True)
    targets = [a or b for a, b in INLINE_LINK_RE.findall(text)]
    targets += [a or b for a, b in REF_DEF_RE.findall(text)]
    return targets


def split_frontmatter(text: str) -> tuple[str, str]:
    """Split YAML frontmatter and markdown body; the closing line must be exactly '---'."""
    lines = text.lstrip("\ufeff").splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        raise ValueError("must start with '---' on line 1")
    for index in range(1, len(lines)):
        if lines[index].rstrip("\r\n") == "---":
            return "".join(lines[1:index]), "".join(lines[index + 1 :])
    raise ValueError("frontmatter is not closed with '---'")


def clean_scalar(value: str) -> str:
    """Strip matching quotes or a trailing ' # comment' from a single-line value."""
    value = value.strip()
    if value[:1] in {"'", '"'}:
        end = value.find(value[0], 1)
        if end != -1:
            return value[1:end]
    return re.split(r"\s#", value, maxsplit=1)[0].strip()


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
            value = match.group(2).strip()
            buffer = [] if value in {">", ">-", "|", "|-"} else [clean_scalar(value)]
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
    text = read(path, root, errors)
    if text is None:
        return
    first_line = text.splitlines()[0:1]
    if not first_line or first_line[0].strip() != CANONICAL_LICENSE_PREFIX:
        errors.append(
            f"LICENSE: line 1 must be exactly '{CANONICAL_LICENSE_PREFIX}' for standard SPDX detection"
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
    text = read(path, root, errors)
    if text is None:
        return None, {}

    try:
        block, body = split_frontmatter(text)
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
        errors.append(
            f"SKILL.md: name '{name}' does not match folder '{root.name}'; "
            "rename the folder (GitHub ZIP downloads add a '-main' suffix)"
        )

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
    """Verify backticked repo paths and markdown links (inline and reference-style) resolve."""
    for path in md_files(root):
        text = read(path, root, errors)
        if text is None:
            continue
        rel = path.relative_to(root)

        for target in BACKTICK_PATH_RE.findall(strip_code(text)):
            if target.startswith(("http", "/")) or "*" in target:
                continue
            if "/" not in target and target.rsplit(".", 1)[1] not in DOC_EXTS:
                continue
            candidates = [(path.parent / target).resolve(), (root / target).resolve()]
            inside = [candidate for candidate in candidates if root in candidate.parents]
            if not inside:
                errors.append(f"{rel}: path reference `{target}` escapes the repository")
                continue
            if not any(candidate.is_file() for candidate in inside):
                errors.append(f"{rel}: broken path reference `{target}`")

        for target in markdown_targets(text):
            if SCHEME_RE.match(target) or target.startswith("#"):
                continue
            file_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not file_part:
                continue
            base = root if file_part.startswith("/") else path.parent
            resolved = (base / file_part.lstrip("/")).resolve()
            if root not in resolved.parents:
                errors.append(f"{rel}: markdown link escapes the repository ({target})")
            elif not resolved.is_file():
                errors.append(f"{rel}: broken markdown link ({target})")


def _normalise(item: str) -> str:
    return re.sub(r"\s+", " ", item.strip().rstrip(".").lower())


def _bullets_after(lines: list[str], start: int, prefix: str) -> list[str]:
    """Collect consecutive bullet lines that follow `start`, skipping leading blank lines."""
    index = start + 1
    while index < len(lines) and not lines[index].strip():
        index += 1
    items: list[str] = []
    while index < len(lines) and lines[index].startswith(prefix):
        items.append(lines[index][len(prefix) :].strip().rstrip("."))
        index += 1
    return items


def hard_fails_in_skill(body: str) -> list[str]:
    lines = body.splitlines()
    for index, line in enumerate(lines):
        if re.match(r"^Hard fail", line):
            items = _bullets_after(lines, index, "- ")
            if items:
                return items
    return []


def hard_fails_in_scorecard(text: str) -> list[str]:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if re.match(r"^#{1,6}\s+Hard fail", line):
            items = _bullets_after(lines, index, "- [ ] ")
            if items:
                return items
    return []


def check_parity(root: Path, skill_body: str | None, errors: list[str]) -> None:
    """Check headings, section references, rubric, gate value, and hard-fail parity."""
    if skill_body is None:
        return

    numbers = [int(n) for n in SKILL_HEADING_RE.findall(skill_body)]
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append(
            f"SKILL.md: heading sequence {numbers} must run 1..{len(numbers)} "
            "with no gaps or duplicates"
        )
    sections = {str(n) for n in numbers}
    for match in SELF_SECTION_REF_RE.finditer(skill_body):
        sec = match.group(1)
        prefix = skill_body[max(0, match.start() - 80) : match.start()]
        owner = MD_REF_IN_TEXT_RE.search(prefix)
        if owner and not owner.group(1).endswith("SKILL.md"):
            continue  # the number belongs to another reference file, not this one
        if sec not in sections:
            errors.append(f"SKILL.md: references missing section {sec}")

    for path in md_files(root):
        text = read(path, root, errors)
        if text is None:
            continue
        for sec in SKILL_SECTION_REF_RE.findall(text):
            if sec not in sections:
                errors.append(f"{path.relative_to(root)}: references missing SKILL.md section {sec}")

    gates: dict[str, set[str]] = {}
    for rel in ("SKILL.md", "README.md", "assets/scorecard.md"):
        fpath = root / rel
        if not fpath.is_file():
            continue
        content = read(fpath, root, errors)
        if content is None:
            continue
        found = set(GATE_RE.findall(content))
        if "0-3" not in content or not found:
            errors.append(f"{rel}: expected 0-3 rubric scale and 12/15 gate")
        gates[rel] = found
    if len({frozenset(value) for value in gates.values()}) > 1:
        detail = ", ".join(f"{rel}={'/'.join(sorted(v))}" for rel, v in gates.items())
        errors.append(f"gate score differs across files: {detail}")

    scorecard_path = root / "assets/scorecard.md"
    scorecard_text = read(scorecard_path, root, errors) if scorecard_path.is_file() else None

    for rel, text in (("SKILL.md", skill_body), ("assets/scorecard.md", scorecard_text)):
        if text is None:
            continue
        found = set(re.findall(r"^\|\s*(" + "|".join(DIMENSIONS) + r")\s*\|", text, re.MULTILINE))
        missing = [d for d in DIMENSIONS if d not in found]
        if missing:
            errors.append(f"{rel}: rubric is missing dimension(s): {', '.join(missing)}")

    if scorecard_text is None:
        return
    skill_fails = hard_fails_in_skill(skill_body)
    scorecard_fails = hard_fails_in_scorecard(scorecard_text)
    if not skill_fails:
        errors.append("no hard-fail list found in SKILL.md (a line starting 'Hard fail' plus bullets)")
    if not scorecard_fails:
        errors.append("no hard-fail checklist found in assets/scorecard.md")
    if skill_fails and scorecard_fails:
        left = {_normalise(i): i for i in skill_fails}
        right = {_normalise(i): i for i in scorecard_fails}
        if left.keys() != right.keys() or len(skill_fails) != len(scorecard_fails):
            only_skill = [left[k] for k in left.keys() - right.keys()]
            only_card = [right[k] for k in right.keys() - left.keys()]
            errors.append(
                f"hard-fail parity mismatch: SKILL.md has {len(skill_fails)}, scorecard.md has "
                f"{len(scorecard_fails)}; only in SKILL.md: {only_skill}; only in scorecard.md: {only_card}"
            )


def section_text(body: str, number: int) -> str:
    """Return the text under `## <number>. ...` up to the next `## ` heading."""
    match = re.search(rf"^##\s+{number}\.\s+.*$", body, re.MULTILINE)
    if match is None:
        return ""
    rest = body[match.end() :]
    nxt = re.search(r"^##\s+", rest, re.MULTILINE)
    return rest[: nxt.start()] if nxt else rest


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
    handoff = section_text(skill_body, 9)
    if not handoff.strip():
        errors.append("SKILL.md: section 9 'Composing with other skills' is missing")
    else:
        for skill in INTEROP_SKILLS:
            if skill not in handoff:
                errors.append(f"SKILL.md: section 9 must name the '{skill}' handoff")
        for needle, label in INTEROP_RULES:
            if needle not in handoff:
                errors.append(f"SKILL.md: section 9 must state {label}")

    for number, needle, label in SECTION_RULES:
        if needle not in section_text(skill_body, number):
            errors.append(f"SKILL.md: section {number} must {label} (missing {needle!r})")

    index = ""
    for name in ("SKILL.md", "README.md"):
        fpath = root / name
        if fpath.is_file():
            index += read(fpath, root, errors) or ""
    for folder in ("references", "assets"):
        for ref in sorted((root / folder).rglob("*.md")):
            rel = ref.relative_to(root).as_posix()
            if rel not in index:
                errors.append(f"{rel}: orphan reference, not named by path in SKILL.md or README.md")


def check_examples(root: Path, errors: list[str]) -> None:
    """Examples must end with the 4-block contract in a fenced block and avoid temp-path locators."""
    for path in sorted((root / "examples").glob("*.md")):
        text = read(path, root, errors)
        if text is None:
            continue
        rel = path.relative_to(root)
        if TEMP_PATH_RE.search(text):
            errors.append(f"{rel}: temp path used as a locator; cite a durable one")

        blocks = list(FENCE_RE.finditer(text))
        if not blocks:
            errors.append(f"{rel}: output contract must be the final fenced block; none found")
            continue
        last = blocks[-1]
        if text[last.end() :].strip():
            errors.append(f"{rel}: text after the output contract; it must end the file")
        body = last.group(1)
        positions = []
        for label in CONTRACT_BLOCKS:
            match = re.search(rf"^{re.escape(label)}", body, re.MULTILINE)
            if match is None:
                errors.append(f"{rel}: output contract is missing '{label}'")
            else:
                positions.append(match.start())
        if len(positions) == len(CONTRACT_BLOCKS) and positions != sorted(positions):
            errors.append(f"{rel}: output contract labels are out of order")


def check_modes(root: Path, skill_body: str | None, errors: list[str]) -> None:
    """Keep documented run modes equal to RUN_MODES and catch modes that were removed."""
    if skill_body is not None:
        section_one = section_text(skill_body, 1).lower()
        for mode in sorted(RUN_MODES):
            if f"**{mode}**" not in section_one:
                errors.append(f"SKILL.md: section 1 must define the '{mode}' run mode")
    for path in [*md_files(root), root / "evals" / "cases.json"]:
        if not path.is_file():
            continue
        text = read(path, root, errors)
        if text is None:
            continue
        match = STALE_MODE_RE.search(text)
        if match:
            errors.append(
                f"{path.relative_to(root)}: removed run mode {match.group(0)!r}; "
                f"modes are {', '.join(sorted(RUN_MODES))}"
            )


def check_evals(root: Path, errors: list[str]) -> None:
    """cases.json must parse, use valid fields and modes, and match evals/README.md."""
    path = root / "evals" / "cases.json"
    if not path.is_file():
        return
    text = read(path, root, errors)
    if text is None:
        return
    try:
        cases = json.loads(text).get("cases", [])
    except (ValueError, AttributeError) as exc:
        errors.append(f"evals/cases.json: invalid JSON ({exc})")
        return
    ids = [c.get("id") for c in cases if isinstance(c, dict)]
    if len(ids) != len(cases) or len(set(ids)) != len(ids):
        errors.append("evals/cases.json: cases must be objects with unique ids")
    for case in cases:
        if not isinstance(case, dict):
            continue
        label = case.get("id")
        missing = EVAL_KEYS - set(case)
        if missing:
            errors.append(f"evals/cases.json: case {label!r} missing {sorted(missing)}")
        mode = case.get("expected_mode")
        if "expected_mode" in case and mode not in RUN_MODES:
            errors.append(
                f"evals/cases.json: case {label!r} expected_mode {mode!r} must be one of {sorted(RUN_MODES)}"
            )
        for key in ("must_do", "must_not_do"):
            value = case.get(key)
            if key in case and not (
                isinstance(value, list) and value and all(isinstance(v, str) and v.strip() for v in value)
            ):
                errors.append(f"evals/cases.json: case {label!r} {key} must be a non-empty list of strings")
    readme = root / "evals" / "README.md"
    if readme.is_file():
        listed = read(readme, root, errors) or ""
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
    check_modes(root, skill_body, errors)
    check_efficiency(root, skill_body, skill_meta, errors)
    check_examples(root, errors)
    check_evals(root, errors)
    return list(dict.fromkeys(errors))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the skill package.")
    parser.add_argument("--root", type=Path, help="skill folder to validate (default: this repository)")
    args = parser.parse_args(argv)
    root = (args.root or Path(__file__).parent.parent).resolve()
    if not root.is_dir():
        print(f"error: not a directory: {root}")
        return 1

    errors = validate_repo(root)
    if errors:
        for error in errors:
            print(f"error: {error}")
        return 1

    print(
        f"ok: {root.name} passed license, frontmatter, naming, link, parity, mode, example, and eval checks"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
