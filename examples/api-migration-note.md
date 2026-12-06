# Worked Example: API Migration Note (Hard Gate, passes)

End-to-end trace of RAS on a judged deliverable. A failing run is in `examples/gate-fail-note.md`.

Request: "Write a team-facing migration note explaining how to replace `pkg_resources` in Python 3.12+ with `importlib.metadata` for our CLI plugin loader."

## Activation check

External audience (a team that will act on it), material API claims, multi-step synthesis plus code, and wrong guidance that breaks plugin loading and is slow to undo. Four boxes and a Hard signal (irreversible breakage): Hard.

## Phase 1: Brief (working copy, kept in temp)

1. Audience: backend engineers migrating a Python 3.12 CLI plugin loader.
2. Success: every API symbol exists in 3.12, the snippet runs, failure and empty cases are handled.
3. Constraints: Python 3.12+, stdlib only, markdown.
4. Unknowns: the legacy entry-point group name (`mycli.plugins` assumed).
5. Failure modes: dict-style `entry_points()["group"]`, no handling of broken plugins, a venv claim "tested" on the system interpreter.
6. Mode: hard.

## Phases 2 and 3: Evidence table

Code exception applies: primary docs for the version in use plus an observed run. Locators point to the appendix below, so they survive deleting the temp copies.

| ID | Claim | Source | Tier | Source date | Locator | Supports? | Confidence | Note |
|---|---|---|---|---|---|---|---|---|
| C1 | In 3.12, `setuptools` is not pre-installed in `venv` environments, so `pkg_resources` is unavailable there until `setuptools` is installed | Python 3.12 What's New (gh-95299 entry) | S1 | 2023-10-02 | docs.python.org/3.12/whatsnew/3.12.html; Appendix A1 | yes | V | Tested in a fresh 3.12 venv, not the system interpreter |
| C2 | `entry_points()` always returns an `EntryPoints` object in 3.12; indexing it by group name fails | `importlib.metadata` docs, versionchanged 3.12 | S1 | 2023-10-02 | docs.python.org/3.12/library/importlib.metadata.html; Appendix A2 | yes | V | `.select(group=...)` is the 3.12 replacement |
| C3 | `ep.load()` can raise `AttributeError`, `ModuleNotFoundError`, or any exception from the target module's top-level code | Observed run (docs describe `load()` only as resolving the value) | S1 | 2026-12-01 | Appendix A3 | yes | V | Error types beyond what the docs state |

C1 is tested in a fresh venv on purpose: the system interpreter can still ship `pkg_resources`, so a shell import proves nothing about venvs.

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
            raise RuntimeError(f"Failed to load plugin {ep.name!r} ({ep.value})") from exc
    return loaded
```

Pass `group=...` or call `.select(group=...)`; `entry_points()["group"]` raises `KeyError`. An unknown group returns an empty collection, so `load_plugins("no.such.group")` returns `{}`.

### Appendix A: evidence runs (Python 3.12.3, 2026-12-01)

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

Verifier: single-agent clean re-run (no subagent available); every command above re-executed from scratch.

| Dimension | Score | Evidence / locator | Note |
|---|---|---|---|
| Accuracy | 3 | C1 to C3 all V; Appendix A1 to A3 | No S or A claims |
| Completeness | 2 | Brief criteria 1 to 3 met; A3 | Duplicate entry-point names across distributions not handled |
| Domain craft | 3 | `references/domains/code.md` definition of done | Failure path executed, no dead code, versions stated |
| Structure | 3 | Headings read in order: replace, snippet, behavior change, evidence | Every section advances the migration |
| Traceability | 3 | Every claim row has a locator inside this file or a stable docs URL | No temp paths |

Total: 14 / 15. No zero, no hard fail. Spot check (3 claims, coverage 3/3): C1, C2, C3 re-run from scratch, results unchanged.

## Output contract

```text
Assumptions: Entry-point group is "mycli.plugins"; callers want broken plugins to fail loudly, not be skipped.
Verification: 3 V, 0 S, 0 A, 0 U. Checked against the 3.12 docs and observed runs on Python 3.12.3.
Limitations: Covers entry-point discovery and loading only. Does not cover duplicate names across distributions or the `pkg_resources.resource_filename` migration (use importlib.resources).
Next check: In your project's 3.12 venv, run `python -c "from importlib.metadata import entry_points; print(entry_points(group='mycli.plugins'))"`.
```
