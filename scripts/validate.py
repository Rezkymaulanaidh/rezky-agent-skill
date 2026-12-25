#!/usr/bin/env python3
"""Validate the repository's structure and cross-file contracts.

Exit code 0 when all checks pass, 1 when any error is found. Warnings do not
fail the build; they flag platform limits and drift that is worth knowing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from ras_common import (
    CANONICAL_LICENSE_PREFIX,
    CONTRACT_BLOCKS,
    DESCRIPTION_WARN,
    DIMENSIONS,
    FENCE,
    GATE_POINTS,
    HARD_FAIL_COUNT,
    HEADING,
    INLINE_CODE,
    MD_LINK,
    MIN_EVAL_CASES,
    NAME,
    REF_LINK,
    REPO_PATH,
    REQUIRED,
    SEMVER,
    SKILL_WARN_BYTES,
    TIERS,
    Report,
    anchors,
    bullets,
    extract_named,
    extract_section,
    md_files,
    parse_frontmatter,
    read,
    split_frontmatter,
    strip_code,
)

AGENTS_WARN_BYTES = 12_000

def check_agents(root: Path, report: Report) -> None:
    path = root / "AGENTS.md"
    if not path.exists():
        report.error("AGENTS.md: missing")
        return

    text = read(path)

    if not text.startswith("# AGENT RULES"):
        report.error("AGENTS.md: must start with '# AGENT RULES'")
    if "NON-NEGOTIABLE" in text:
        report.error("AGENTS.md: must not use the old NON-NEGOTIABLE title")

    numbers = re.findall(r"^##\s+(\d+)\.", text, re.MULTILINE)
    if numbers != [str(i) for i in range(1, 7)]:
        report.error(f"AGENTS.md: sections must be numbered 1..6, found {numbers}")

    required_headings = (
        "ALWAYS ASK",
        "TIER CLASSIFICATION",
        "KARPATHY",
        "RAS",
        "CODEBASE MEMORY MCP",
        "SUB-AGENTS",
    )
    for heading in required_headings:
        if not re.search(
            rf"^##\s+\d+\.\s+.*{re.escape(heading)}", text, re.MULTILINE
        ):
            report.error(f"AGENTS.md: missing section {heading!r}")

    required = (
        "Karpathy",
        "RAS",
        "rezky-agent-skill",
        "Codebase Memory MCP",
        "`skip`",
        "`light`",
        "`standard`",
        "`deep`",
        "`OFF`",
        "Ambiguity resolves down",
        "75/100",
        "Accuracy ≥2",
        "Traceability ≥2",
        "0 hard fails",
        "max 3 rounds",
        "Assumptions",
        "Verification",
        "Limitations",
        "Next check",
        "`Checked:`",
        "V (verified)",
        "S1/S2/S3",
        "N≥1",
        "N=0",
        "No nesting",
        "spawn events",
        "RAS audit subagent",
        "constraint > craft > format > style",
    )
    for needle in required:
        if needle not in text:
            report.error(f"AGENTS.md: missing required text {needle!r}")

    if "explicit approval" not in text and "approval of declared" not in text:
        report.error("AGENTS.md: sub-agent approval gate is not stated")

    if text.count("```") % 2:
        report.error("AGENTS.md: unbalanced code fences")

    size = len(text.encode("utf-8"))
    if size > AGENTS_WARN_BYTES:
        report.warn(f"AGENTS.md: {size} bytes; consider trimming")

def check_license(root: Path, report: Report) -> None:
    path = root / "LICENSE"
    if not path.exists():
        report.error("LICENSE: missing")
        return
    text = read(path)
    if not text.startswith(CANONICAL_LICENSE_PREFIX):
        report.error("LICENSE: must start with the MIT license text")
    for phrase in (
        "Permission is hereby granted",
        "THE SOFTWARE IS PROVIDED",
        "MIT License",
    ):
        if phrase not in text:
            report.error(f"LICENSE: missing phrase {phrase!r}")
    if "Copyright (c) 2026" not in text:
        report.error("LICENSE: copyright line must name the year 2026")


def check_skill(root: Path, report: Report) -> None:
    path = root / "SKILL.md"
    if not path.exists():
        report.error("SKILL.md: missing")
        return
    text = read(path)
    block, body = split_frontmatter(text)
    if not block:
        report.error("SKILL.md: missing or malformed frontmatter")
        return
    data = parse_frontmatter(block)
    name = data.get("name", "")
    description = data.get("description", "")
    if not NAME.match(name):
        report.error("SKILL.md: name must be lowercase letters, digits, and hyphens")
    if name and name != root.name:
        report.error(f"SKILL.md: name {name!r} must match folder {root.name!r}")
    if not description:
        report.error("SKILL.md: description is required")
    if "Use " not in description:
        report.error("SKILL.md: description must state when to use the skill")
    if "Skip " not in description:
        report.error("SKILL.md: description must state what to skip")
    if len(description) > DESCRIPTION_WARN:
        report.warn(
            f"SKILL.md: description is {len(description)} chars; most runtimes truncate at "
            f"{DESCRIPTION_WARN}"
        )
    if not body.strip():
        report.error("SKILL.md: body is empty")
    size = len(text.encode("utf-8"))
    if size > SKILL_WARN_BYTES:
        report.warn(
            f"SKILL.md: {size} bytes; large always-loaded cost, consider moving detail"
        )
    for tier in TIERS:
        if (
            f"**{tier.capitalize()}**" not in body
            and f"**{tier.capitalize()}**" not in text
        ):
            report.error(f"SKILL.md: tier {tier!r} is not defined in section 1")


def repo_targets(text: str) -> list[tuple[str, bool]]:
    """Return (target, repo_root_relative) pairs.

    Markdown links resolve relative to the file that contains them, as they do
    on GitHub. Backticked repository paths are a documentation convention and
    resolve from the repository root.
    """

    targets = [(t, False) for t in MD_LINK.findall(strip_code(text))]
    targets += [(t, False) for t in REF_LINK.findall(strip_code(text))]
    targets += [
        (token, True)
        for token in INLINE_CODE.findall(text)
        if REPO_PATH.match(token) and not token.startswith("http")
    ]
    return targets


def check_links(root: Path, report: Report) -> None:
    for path in md_files(root):
        text = read(path)
        rel = path.relative_to(root)
        for target, from_root in repo_targets(text):
            if target.startswith(("http://", "https://", "mailto:", "tel:", "#")):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            file_part, _, anchor = target.partition("#")
            file_part = file_part.split("?", 1)[0]
            if not file_part:
                candidate = path
            elif file_part.startswith("/"):
                candidate = root / file_part.lstrip("/")
            elif from_root:
                candidate = (root / file_part).resolve()
            else:
                candidate = (path.parent / file_part).resolve()
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                report.error(f"{rel}: link escapes the repository: {target}")
                continue
            if not candidate.exists():
                report.error(f"{rel}: broken link: {target}")
                continue
            if anchor and candidate.suffix == ".md":
                if anchor not in anchors(read(candidate)):
                    report.error(f"{rel}: missing anchor #{anchor} in {target}")


def parse_weight_table(text: str) -> dict[str, int]:
    found: dict[str, int] = {}
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] not in DIMENSIONS:
            continue
        if re.fullmatch(r"\d+", cells[1]):
            found[cells[0]] = int(cells[1])
    return found


def check_parity(root: Path, report: Report) -> None:
    skill = read(root / "SKILL.md")
    scorecard = read(root / "assets" / "scorecard.md")
    readme = read(root / "README.md")

    numbers = [int(match.group(1)) for match in HEADING.finditer(skill)]
    if numbers != list(range(1, len(numbers) + 1)):
        report.error(
            f"SKILL.md: headings must be numbered 1..N in order, found {numbers}"
        )

    skill_weights = parse_weight_table(skill)
    card_weights = parse_weight_table(scorecard)
    if skill_weights != DIMENSIONS:
        report.error(
            f"SKILL.md: dimension weights must be {DIMENSIONS}, found {skill_weights}"
        )
    if card_weights != DIMENSIONS:
        report.error(
            f"assets/scorecard.md: weights must be {DIMENSIONS}, found {card_weights}"
        )

    skill_fails = bullets(extract_section(skill, 7))
    card_fails = bullets(extract_named(scorecard, "Hard fails"))
    if len(skill_fails) != HARD_FAIL_COUNT:
        report.error(
            f"SKILL.md: expected {HARD_FAIL_COUNT} hard fails, found {len(skill_fails)}"
        )
    if skill_fails and card_fails and skill_fails != card_fails:
        report.error("SKILL.md and assets/scorecard.md: hard-fail wording differs")

    if f"{GATE_POINTS}/100" not in skill:
        report.error(f"SKILL.md: gate must state {GATE_POINTS}/100")
    if f"{GATE_POINTS}/100" not in scorecard:
        report.error(f"assets/scorecard.md: gate must state {GATE_POINTS}/100")
    if str(GATE_POINTS) not in readme:
        report.error(f"README.md: gate must mention {GATE_POINTS}")

    for section, needle in ((6, "Precedence"), (7, "self-assessed"), (9, "humanizer")):
        if needle not in extract_section(skill, section):
            report.error(f"SKILL.md section {section}: missing {needle!r}")
    for token in ("karpathy-guidelines", "taste"):
        if token not in extract_section(skill, 9):
            report.error(f"SKILL.md section 9: missing {token!r}")
    for ref in re.findall(r"section\s+(\d+)", skill):
        if not 1 <= int(ref) <= len(numbers):
            report.error(f"SKILL.md: reference to missing section {ref}")


def check_coverage(root: Path, report: Report) -> None:
    skill_path = root / "SKILL.md"
    readme_path = root / "README.md"
    if not skill_path.exists() or not readme_path.exists():
        return
    skill = read(skill_path)
    readme = read(readme_path)
    tracked = [p for p in root.rglob("*") if p.is_file()]
    for path in tracked:
        rel = path.relative_to(root).as_posix()
        if not rel.startswith(("references/", "assets/", "examples/", "docs/")):
            continue
        if rel in skill or rel in readme:
            continue
        parent = rel.rsplit("/", 1)[0] + "/"
        if re.search(re.escape(parent) + r"(?=[`\s)])", skill + "\n" + readme):
            continue
        if rel.startswith("references/domains/") and path.suffix == ".md":
            report.error(f"{rel}: domain module is not named in SKILL.md or README.md")
        else:
            report.error(
                f"{rel}: orphan file, not named by path in SKILL.md or README.md"
            )

    for path in sorted((root / "references" / "domains").glob("*.md")):
        text = read(path)
        for needle in ("## 1.", "Failure modes", "Delivery checks"):
            if needle not in text:
                report.error(f"{path.relative_to(root)}: missing {needle!r}")
        if len(text) < 1_500:
            report.error(f"{path.relative_to(root)}: too thin ({len(text)} bytes)")


def check_examples(root: Path, report: Report) -> None:
    for path in sorted((root / "examples").glob("*.md")):
        rel = path.relative_to(root)
        text = read(path)
        for token in ("/tmp", "%TEMP%", ".ras/"):
            if token in text:
                report.error(f"{rel}: example must not cite a scratch path ({token})")
        blocks = FENCE.findall(text)
        if not blocks:
            report.error(f"{rel}: missing the contract block")
            continue
        last = blocks[-1].strip()
        if not last.startswith("Assumptions:"):
            report.error(f"{rel}: final fenced block must be the contract")
        positions = [last.find(block) for block in CONTRACT_BLOCKS]
        if -1 in positions or positions != sorted(positions):
            report.error(f"{rel}: contract labels missing or out of order")
        tail = text.rsplit("```", 1)[-1].strip()
        if tail:
            report.error(f"{rel}: content after the contract block")
        for match in re.finditer(r"Total:\s*(\d+)/100", last):
            value = int(match.group(1))
            if not 0 <= value <= 100:
                report.error(f"{rel}: score {value} outside 0-100")


def check_evals(root: Path, report: Report) -> None:
    path = root / "evals" / "cases.json"
    if not path.exists():
        report.error("evals/cases.json: missing")
        return
    try:
        cases = json.loads(read(path))
    except json.JSONDecodeError as exc:
        report.error(f"evals/cases.json: invalid JSON: {exc}")
        return
    if not isinstance(cases, list) or len(cases) < MIN_EVAL_CASES:
        report.error(f"evals/cases.json: expected at least {MIN_EVAL_CASES} cases")
        return
    seen: set[str] = set()
    tiers: set[str] = set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            report.error(f"evals/cases.json: case {index} is not an object")
            continue
        cid = case.get("id")
        if not isinstance(cid, str) or not cid:
            report.error(f"evals/cases.json: case {index} has no id")
            continue
        if cid in seen:
            report.error(f"evals/cases.json: duplicate id {cid!r}")
        seen.add(cid)
        tier = case.get("expected_tier")
        if tier not in TIERS:
            report.error(f"evals/cases.json: {cid} has invalid tier {tier!r}")
        else:
            tiers.add(tier)
        for key in ("prompt", "must_do", "must_not_do"):
            value = case.get(key)
            if key == "prompt" and (not isinstance(value, str) or not value.strip()):
                report.error(f"evals/cases.json: {cid} needs a prompt")
            if key != "prompt" and (
                not isinstance(value, list)
                or not value
                or not all(isinstance(item, str) and item.strip() for item in value)
            ):
                report.error(f"evals/cases.json: {cid} needs a non-empty {key} list")
    missing = set(TIERS) - tiers
    if missing:
        report.error(f"evals/cases.json: no case covers tier(s) {sorted(missing)}")
    readme = root / "evals" / "README.md"
    if readme.exists():
        listing = read(readme)
        for cid in seen:
            if cid not in listing:
                report.error(f"evals/README.md: case {cid!r} is not listed")


def check_docs(root: Path, report: Report) -> None:
    version_path = root / "VERSION"
    if not version_path.exists():
        report.error("VERSION: missing")
    else:
        version = read(version_path).strip()
        if not SEMVER.match(version):
            report.error(f"VERSION: {version!r} is not semver")
        changelog = root / "CHANGELOG.md"
        if not changelog.exists():
            report.error("CHANGELOG.md: missing")
        elif version not in read(changelog):
            report.error(f"CHANGELOG.md: version {version} is not documented")
        marketplace = root / ".claude-plugin" / "marketplace.json"
        if marketplace.exists():
            try:
                data = json.loads(read(marketplace))
            except json.JSONDecodeError as exc:
                report.error(f"marketplace.json: invalid JSON: {exc}")
            else:
                metadata = data.get("metadata")
                if not isinstance(metadata, dict):
                    report.error("marketplace.json: metadata must be an object")
                elif metadata.get("version") != version:
                    report.error(
                        "marketplace.json: metadata.version does not match VERSION"
                    )

                plugins = data.get("plugins")
                if not isinstance(plugins, list):
                    report.error("marketplace.json: plugins must be a list")
                else:
                    licenses = {
                        plugin.get("license")
                        for plugin in plugins
                        if isinstance(plugin, dict)
                    }
                    if "MIT" not in licenses:
                        report.error("marketplace.json: plugin license must be MIT")

    gitignore = root / ".gitignore"
    if not gitignore.exists() or ".ras/" not in read(gitignore):
        report.error(".gitignore: must ignore the .ras/ scratch directory")

    workflow = root / ".github" / "workflows" / "validate.yml"
    if not workflow.exists():
        report.error(".github/workflows/validate.yml: missing")
    else:
        text = read(workflow)
        for needle in ("validate.py", "unittest", "eval_run.py"):
            if needle not in text:
                report.error(f"validate.yml: must run {needle}")

    for name in ("docs/adding-a-domain.md", "docs/migration-v2.md"):
        if not (root / name).exists():
            report.error(f"{name}: missing")

def check_agents(root: Path, report: Report) -> None:
    path = root / "AGENTS.md"
    if not path.exists():
        report.error("AGENTS.md: missing")
        return

    text = path.read_text(encoding="utf-8")

    if not text.startswith("# AGENT RULES"):
        report.error("AGENTS.md: must start with '# AGENT RULES'")
    if "NON-NEGOTIABLE" in text:
        report.error("AGENTS.md: must not use the old NON-NEGOTIABLE title")

    for heading in (
        "ALWAYS ASK",
        "TIER CLASSIFICATION",
        "KARPATHY",
        "RAS",
        "CODEBASE MEMORY MCP",
        "SUB-AGENTS",
    ):
        if heading not in text:
            report.error(f"AGENTS.md: missing section {heading!r}")

    for needle in (
        "Karpathy",
        "rezky-agent-skill",
        "Codebase Memory MCP",
        "`skip`",
        "`light`",
        "`standard`",
        "`deep`",
        "`OFF`",
        "Ambiguity resolves down",
        "75/100",
        "Accuracy ≥2",
        "Traceability ≥2",
        "0 hard fails",
        "max 3 rounds",
        "Assumptions",
        "Verification",
        "Limitations",
        "Next check",
        "`Checked:`",
        "V (verified)",
        "S1/S2/S3",
        "N≥1",
        "N=0",
        "explicit approval",
        "No nesting",
        "spawn events",
        "RAS audit subagent",
        "constraint > craft > format > style",
    ):
        if needle not in text:
            report.error(f"AGENTS.md: missing required text {needle!r}")

    if text.count("```") % 2:
        report.error("AGENTS.md: unbalanced code fences")

    size = len(text.encode("utf-8"))
    if size > 12000:
        report.warnings.append(f"AGENTS.md: {size} bytes; consider trimming")

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    report = Report()

    for name in REQUIRED:
        if not (root / name).exists():
            report.error(f"{name}: missing")

    if (root / "LICENSE").exists():
        check_license(root, report)
    if (root / "SKILL.md").exists():
        check_skill(root, report)
    check_agents(root, report)
    check_links(root, report)
    if (root / "README.md").exists() and (root / "assets" / "scorecard.md").exists():
        check_parity(root, report)
    check_coverage(root, report)
    check_examples(root, report)
    check_evals(root, report)
    check_docs(root, report)

    for message in report.warnings:
        print(f"warning: {message}")
    for message in report.errors:
        print(f"error: {message}")
    if report.errors:
        print(f"\n{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
        return 1
    if not args.quiet:
        print(
            f"ok: structure, links, parity, modules, examples, evals ({len(report.warnings)} warning(s))"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
