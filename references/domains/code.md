# Code

For a change someone will run, review, or maintain. The craft minimum: it runs from a clean checkout, failure paths are handled, and there is no speculative abstraction.

## 1. Definition of done

- A clean checkout builds, runs, and tests with one documented command.
- The change does what the request says, and nothing unrelated.
- Failure paths return an error the caller can act on.
- No dead code, commented-out blocks, or TODO in the deliverable.
- Tests cover the new behavior and at least one failure case.
- Dependencies are pinned and verified to exist.
- The diff is readable: one purpose, no drive-by rewrite.

## 2. Before coding

Read the surrounding code and match its naming, structure, and error style. Then state:

- The behavior change in one sentence.
- The smallest diff that achieves it.
- How you will verify it, including the failure case.
- What you are deliberately not changing.

If the request has two plausible interpretations that change the design, ask. If the assumption is low-risk, state it and proceed.

## 3. Abstraction

- One use: inline it.
- Two uses: a function.
- Three or more, or a real boundary: a module.
- Do not add a configuration flag, interface, or layer for a case that does not exist yet.
- Delete the old path when you replace it; a compatibility shim needs a named consumer and a removal date.

## 4. Naming and structure

- Names reveal intent: `retry_with_backoff`, not `helper2`.
- One function does one thing at one level of abstraction.
- Validate at the boundary; trust the inside.
- Fail loudly with context: what was expected, what arrived, where.
- Comments explain why, not what. A comment that restates the code is noise.
- Configuration is explicit; no hidden global state.

## 5. Tests

- One behavior per test, named for the behavior.
- Arrange, act, assert; no logic in the test that can be wrong.
- Cover the happy path, a boundary, and a failure.
- A test that cannot fail is not a test.
- Run the suite before and after; report the counts.
- For a bug fix, write the failing test first, then fix it.

## 6. Dependencies and versions

- Check the package name and owner on the registry; typosquats are real.
- Pin the version and commit the lockfile.
- Confirm the API exists in the installed version, not the latest docs.
- Read install scripts for small or unfamiliar packages.
- Remove an unused dependency in the same change that stops using it.
- A dependency with no license or no repository is a risk to name.

## 7. Security basics

- No secret in code, logs, tests, or examples.
- Parameterized queries; never string-concatenate SQL.
- Escape at render, not at input.
- Resolve paths and reject traversal.
- Do not deserialize untrusted data with a unsafe loader.
- Do not pass untrusted strings to a shell.
- Least privilege for tokens, files, and network.
- A security claim needs the scope and version; `references/domains/security.md`.

## 8. Performance and reliability

- Measure before optimizing; name the workload and the baseline.
- State the complexity that matters, not every loop.
- Timeouts, retries with backoff, and idempotency for network calls.
- Bound memory: stream large inputs, cap queues.
- Log the event, not the secret; include a request ID.
- A migration has a rollback or a forward fix, and a backup.

## 9. Review

- Read the diff as a reviewer: every hunk has a reason.
- Check the failure path first; happy paths are easy.
- Run the tests and the linter, and read the raw output.
- Confirm the change works in the target environment, not only locally.
- Look for secrets, debug prints, and stray files before committing.

## 10. Failure modes

| Failure | Symptom |
|---|---|
| Speculative abstraction | An interface with one implementation |
| Hidden global | A test passes alone, fails in suite |
| Swallowed error | A failure returns success |
| Unpinned dependency | Build breaks next week |
| Version drift | Code uses an API absent from the lockfile |
| Secret in repo | A token in history |
| String-built SQL | Injection |
| No failure test | The error path ships broken |
| Drive-by rewrite | The diff hides the actual change |
| TODO in deliverable | Unfinished work presented as done |

## 11. Delivery checks

- [ ] Clean checkout, one command, tests pass.
- [ ] Failure case tested and handled.
- [ ] Diff is minimal and explained.
- [ ] Dependencies pinned and verified.
- [ ] No secret, debug print, or dead code.
- [ ] Docs updated where behavior changed.
- [ ] The contract names the command and the result.
