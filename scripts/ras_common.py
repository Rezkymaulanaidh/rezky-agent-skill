"""Shared constants and parsing helpers for the repository checks.

`validate.py` and `eval_run.py` import from here so both scripts use the same
frontmatter parser, heading extractor, and slug rules.
"""

from __future__ import annotations

import re
from pathlib import Path

REQUIRED = ("SKILL.md", "README.md", "LICENSE", "AGENTS.md")
CANONICAL_LICENSE_PREFIX = "MIT License"
TIERS = ("skip", "light", "standard", "deep")
CONTRACT_BLOCKS = ("Assumptions:", "Verification:", "Limitations:", "Next check:")
DIMENSIONS = {
    "Accuracy": 30,
    "Traceability": 25,
    "Completeness": 20,
    "Domain craft": 15,
    "Structure": 10,
}
GATE_POINTS = 75
HARD_FAIL_COUNT = 10
DESCRIPTION_WARN = 1024
SKILL_WARN_BYTES = 40_000
MIN_EVAL_CASES = 24
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADING = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$", re.MULTILINE)
FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.DOTALL)
INLINE_CODE = re.compile(r"`([^`\n]+)`")
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_LINK = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
REPO_PATH = re.compile(
    r"^(?:references|assets|examples|evals|scripts|tests|docs|\.github|\.claude-plugin)/[^\s`]+$"
)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def md_files(root: Path) -> list[Path]:
    skip = {".git", "node_modules", "__pycache__", ".venv", "venv", ".ras"}
    return sorted(
        p
        for p in root.rglob("*.md")
        if not any(part in skip for part in p.relative_to(root).parts)
    )


def strip_code(text: str) -> str:
    return INLINE_CODE.sub("", FENCE.sub("", text))


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---", 4)
    if end == -1:
        return "", text
    return text[4:end], text[end + 4 :]


def clean_scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value.strip()


def parse_frontmatter(block: str) -> dict[str, str]:
    data: dict[str, str] = {}
    key = None
    folded: list[str] = []
    for raw in block.splitlines():
        line = raw.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and key is not None:
            folded.append(line.strip())
            continue
        if key is not None and folded:
            data[key] = clean_scalar(" ".join(folded))
            folded = []
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            key = match.group(1)
            rest = match.group(2)
            if rest in (">-", ">", "|", "|-"):
                folded = []
            else:
                data[key] = clean_scalar(rest)
                key = None
    if key is not None and folded:
        data[key] = clean_scalar(" ".join(folded))
    return data


def headings(text: str) -> list[str]:
    return [
        m.group(1).strip()
        for m in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.MULTILINE)
    ]


def slug(title: str) -> str:
    value = title.strip().lower()
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value)
    return value.strip("-")


def anchors(text: str) -> set[str]:
    found: set[str] = set()
    for heading in headings(text):
        value = slug(heading)
        found.add(value)
        # Accept both "#2-the-loop" (GitHub) and "#the-loop" (section title).
        found.add(re.sub(r"^\d+-", "", value))
    found.update(re.findall(r"<a\s+(?:name|id)=\"([^\"]+)\"", text))
    return found


def extract_section(text: str, number: int) -> str:
    match = re.search(
        r"^##\s+" + str(number) + r"\.\s+.*?$(.*?)(?=^##\s+\d+\.|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1) if match else ""


def extract_named(text: str, title: str) -> str:
    match = re.search(
        r"^##\s+" + re.escape(title) + r"\s*$(.*?)(?=^##\s|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1) if match else ""


def bullets(section: str) -> list[str]:
    items: list[str] = []
    started = False
    for line in section.splitlines():
        stripped = line.strip()
        if stripped.startswith(("- ", "* ")):
            item = re.sub(r"^[-*]\s+", "", stripped)
            item = re.sub(r"^\[[ xX]\]\s*", "", item)
            items.append(" ".join(item.split()))
            started = True
        elif started and stripped:
            break
    return items
