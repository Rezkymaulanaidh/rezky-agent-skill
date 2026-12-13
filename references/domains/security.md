# Security review

For an assessment someone will use to change a system. The craft minimum: scope and version are stated, every finding is reproduced, and severity has a stated basis.

## 1. Authorization and scope

Before testing:

- Written authorization from the system owner.
- Scope: domains, hosts, apps, accounts, data, and time window.
- Out of scope: third-party services, production data, social engineering, denial of service.
- Rules of engagement: rate limits, test accounts, escalation contact.
- Environment and commit or version tested.
- Date of the test.

No authorization, no test. A finding from an unauthorized scan is not a deliverable.

## 2. Method

- Threat model first: assets, actors, trust boundaries, entry points.
- STRIDE for design-level threats: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.
- OWASP Top 10 and the ASVS as coverage checklists, not as a substitute for the model.
- Manual verification of every finding; a scanner output is a lead.
- Test authentication, authorization, session, input handling, file upload, deserialization, and secrets.
- Check the dependency versions against advisories for those versions.

## 3. Findings

One finding per issue:

| Field | Content |
|---|---|
| Title | Component, version, and the flaw |
| Severity | CVSS v4 vector or the organization's rubric, with the score |
| Affected | Endpoint, parameter, file, version |
| Preconditions | Authentication, role, configuration |
| Impact | What an attacker gains, in business terms |
| Steps | Minimal reproduction, numbered |
| Evidence | Request/response, screenshot, log, with secrets redacted |
| Fix | The control that removes the class, not only the instance |
| Verification | How the fix was confirmed |

Severity needs a basis. "High" without a vector or a rubric is an opinion.

## 4. CVSS v4

- Score the vulnerability as configured, not the theoretical worst case.
- State the vector string and the metrics that drive it.
- Environmental metrics when the deployment changes the impact.
- Do not inflate severity to get attention; do not deflate it to avoid alarm.
- A CVSS score is not a business risk rating. Add likelihood and asset value when the reader needs a priority.

## 5. Evidence

- Reproduce in a disposable environment or with a test account.
- Record the exact request, response, and timestamp.
- Redact secrets, tokens, personal data, and internal hostnames that are not needed.
- Never include a working exploit against a live third party.
- A screenshot without the reproduction steps is not evidence.
- If you could not reproduce, label it **A** and say what you observed instead.

## 6. Disclosure

- Report privately to the owner first.
- Give a fix window; follow the organization's policy or a recognized coordinated-disclosure timeline.
- Do not publish exploit detail before a fix or an agreed date.
- Credit the reporter if the policy allows and the reporter agrees.
- A deliverable for a class or a client is not a public disclosure.

## 7. Fix and verify

- Name the control: parameterized query, output encoding, authorization check, allowlist, secret rotation.
- A patch for one endpoint does not fix the class; say what else to check.
- Verify the fix with the same reproduction, then a variant.
- Rotate any credential that was exposed.
- Re-scan the affected surface after the fix.

## 8. Failure modes

| Failure | Symptom |
|---|---|
| Scanner dump | A list of alerts, no reproduction |
| Severity inflation | Everything is critical |
| Severity without basis | No vector, no rubric |
| Unauthorized test | No scope document |
| Secret in report | A live token in the evidence |
| Exploit detail | A copy-paste weapon |
| Instance-only fix | The class remains |
| "Secure" from absence | No findings means no test |
| Version mismatch | Advisory for a different version |
| Missing precondition | A finding that needs admin to exploit, unstated |

## 9. Delivery checks

- [ ] Authorization and scope documented.
- [ ] Environment, version, and date stated.
- [ ] Threat model and trust boundaries named.
- [ ] Every finding reproduced, or labelled A.
- [ ] Severity has a vector or rubric.
- [ ] Evidence redacted.
- [ ] Fix names the control and the class.
- [ ] Disclosure path agreed.
