# Domain: Security

Applies to threat models, security reviews, vulnerability reports, hardening guides, and incident write-ups.

## 1. Scope and safety

- State scope, version or commit, environment, and date. A finding without a version cannot be verified.
- Test only systems the user owns or is authorized to test; never run active exploits against third-party systems. Put the authorization assumption in the contract.
- Redact secrets, tokens, personal data, and internal hostnames from the deliverable, and recommend rotating anything that leaked while working.

## 2. Findings

- One finding per issue: affected component and version, impact, preconditions, steps to reproduce, evidence, fix.
- Severity needs a stated basis: a CVSS vector with its version, or the organization's rubric. An adjective alone is not a severity. Keep severity separate from likelihood.
- Every identifier (CVE, CWE, advisory) must resolve to a page that describes this issue.
- A fix names the control and how to confirm it works; "validate input" is not a fix.

## 3. Verification

- Reproduce each finding on the stated version in a disposable environment and record the observed output. An unreproduced finding is **A**.
- Check the fix: the exploit fails after the patch and legitimate use still works.
- For dependencies, check advisories for the installed version, not the latest.
- For a threat model, trace every trust boundary and data flow to a threat or a stated non-goal.

## 4. Failure modes

- Scanner output pasted as findings without triage: false positives, wrong version.
- A severity score that does not match its own vector, or inflated to get attention.
- "Secure" or "no vulnerabilities" claimed from the absence of findings; state what was not tested.
- Exploit detail beyond what the reader needs to fix the issue.

## 5. Verification before delivery

- Each finding has version, steps, and observed evidence.
- Severity basis and every identifier are checked.
- Secrets are redacted and untested areas are listed in Limitations.
