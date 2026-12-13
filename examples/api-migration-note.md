# Worked example: API migration note (Standard, passes)

End-to-end trace of a Standard run. A failing run is in [`gate-fail-note.md`](gate-fail-note.md).

Request: "Write a team-facing migration note explaining how to replace `pkg_resources` in Python 3.12+ with `importlib.metadata` for our CLI plugin loader."

## Activation

External audience that will act on it, material API claims, a code snippet, and a wrong instruction that breaks plugin loading. Two or more signals: **Standard**. It is not Deep because there is one artifact, one audience, and no regulated constraint. The API claims are checked by running the code, not by a literature search.

## Phase 1: Brief

1. Audience: backend engineers migrating a Python 3.12 CLI plugin loader.
2. Decision: replace the call site this sprint, or keep `pkg_resources` and pin `setuptools`.
3. Success: every API symbol exists in 3.12, the snippet runs, failure and empty cases are handled.
4. Constraints: Python 3.12+, stdlib only, Markdown.
5. Unknowns: the legacy entry-point group name (`mycli.plugins` assumed).
6. Tier: Standard. Read `references/domains/code.md` and `references/evidence.md`; `references/artifacts.md` not needed because the output is Markdown.

## Phase 2 and 3: Evidence

The code exception applies: primary docs for the installed version plus an observed run. Locators point into this file, so they survive the run.

| CID | Claim | Material | Source | Tier | Source date | Locator | Supports | Label | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | In 3.12, `setuptools` is not pre-installed in `venv`, so `pkg_resources` is unavailable until it is installed | yes | Python 3.12 What's New (gh-95299) | S1 | 2023-10-02 | docs.python.org/3.12/whatsnew/3.12.html; Appendix A1 | yes | V | Tested in a fresh venv, not the system interpreter |
| C1 | Same claim, second origin | yes | Observed `ModuleNotFoundError` in a clean venv | S1 | 2026-12-01 | Appendix A1 | yes | V | Direct reproduction |
| C2 | `entry_points(group=...)` selects a group in 3.12; indexing the result by group name fails | yes | `importlib.metadata` docs, versionchanged 3.12 | S1 | 2023-10-02 | docs.python.org/3.12/library/importlib.metadata.html; Appendix A2 | yes | V | The `KeyError` was reproduced |
| C2 | Same claim, second origin | yes | Observed `KeyError` and successful `.select(group=...)` | S1 | 2026-12-01 | Appendix A2 | yes | V | Direct reproduction |
| C3 | `ep.load()` can raise `AttributeError`, `ModuleNotFoundError`, or an exception from the target module's top-level code | yes | Observed run; docs describe `load()` only as resolving the value | S1 | 2026-12-01 | Appendix A3 | yes | V | Errors beyond what the docs state |

Coverage: 3 distinct material claims, all with two independent origins, all `V`. No `S`, `A`, or `U` claim carries the conclusion.

## Phase 4: Deliverable

### Migrating plugin loading to `importlib.metadata` (Python 3.12+)

Replace `pkg_resources.iter_entry_points` with `importlib.metadata.entry_points(group=...)`. In a new venv, `pkg_resources` is gone unless you install `setuptools`.

```python
from importlib.metadata import entry_points


def load_plugins(group: str = "mycli.plugins") -> dict[str, object]:
    """Load registered entry points for `group`, failing loudly on broken targets."""
    loaded: dict[str, object] = {}
    for ep in entry_points(group=group):
        try:
            loaded[ep.name] = ep.load()
        except Exception as exc:
            raise RuntimeError(
                f"Failed to load plugin {ep.name!r} ({ep.value})"
            ) from exc
    return loaded
```

Pass `group=...` or call `.select(group=...)`; `entry_points()["group"]` raises `KeyError`. An unknown group returns an empty collection, so `load_plugins("no.such.group")` returns `{}`.

### Appendix A: runs (Python 3.12.3, 2026-12-01)

```text
A1  $ python3.12 -m venv venv312 && ./venv312/bin/python -c "import pkg_resources"
    ModuleNotFoundError: No module named 'pkg_resources'
A2  empty group  : {}
    dict index   : KeyError 'mycli.plugins'
    select       : ['bad_attr', 'bad_mod', 'good']
A3  good -> ok
    bad_attr -> AttributeError
    bad_mod -> ModuleNotFoundError
    broken target: Failed to load plugin 'bad_attr' (json:no_such_name) | cause: AttributeError
```

Setup for A2 and A3: a fake `demo_plugins-1.0.dist-info` on `sys.path` whose `entry_points.txt` registers `good = json:dumps`, `bad_attr = json:no_such_name`, and `bad_mod = no_such_module_xyz:thing` under `mycli.plugins`.

## Phase 5: Scorecard

Tier: Standard. Verifier: deterministic re-run; no subagent was available, so the audit is **self-assessed**. Every command in Appendix A was re-executed from a clean venv.

| Dimension | Score | Points | Evidence / locator | Note |
| --- | --- | --- | --- | --- |
| Accuracy | 3 | 30.0 | C1-C3 all `V`, two origins each; Appendix A1-A3 | No `S` or `A` claim |
| Traceability | 3 | 25.0 | Every claim row has an in-file locator or stable docs URL | No temp paths |
| Completeness | 2 | 13.3 | Brief criteria 1-3 met; A3 | Duplicate entry-point names across distributions not handled |
| Domain craft | 3 | 15.0 | `references/domains/code.md` definition of done | Failure path executed, no dead code, version stated |
| Structure | 3 | 10.0 | Headings read in order: replace, snippet, behavior, evidence | Every section advances the migration |
| **Total** |  | **93.3 / 100** | Gate 75, Accuracy >= 2, Traceability >= 2 | Pass |

Hard fails: none. Spot check 3/3: C1, C2, C3 re-run from scratch, results unchanged.

## Output contract

```text
Assumptions: Entry-point group is "mycli.plugins"; callers want broken plugins to fail loudly, not be skipped.
Verification: 3 material claims, all V, each with two origins. Checked against the 3.12 docs and re-run on Python 3.12.3. Audit is self-assessed; no independent verifier was available.
Limitations: Covers entry-point discovery and loading only. Does not cover duplicate names across distributions or the pkg_resources.resource_filename migration (use importlib.resources).
Next check: In your project's 3.12 venv, run python -c "from importlib.metadata import entry_points; print(entry_points(group='mycli.plugins'))".
```
