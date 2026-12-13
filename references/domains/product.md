# Product, UX, and marketing

For a product decision, a design, or a campaign someone will fund or ship. The craft minimum: the user, the job, and the evidence for the bet are named.

## 1. Start with the decision

A product document exists to change a decision: build, cut, price, launch, or test. State it in one sentence.

- Who decides?
- What will they do differently after reading?
- What would make them say no?

A PRD with no decision is a description. A campaign with no behavior change is decoration.

## 2. User and job

- Name the user segment by behavior, not by demographic alone.
- State the job they are trying to do: "when ___, I want to ___, so I can ___".
- Name the current workaround and its cost.
- Separate the user from the buyer and the blocker when they differ.
- Evidence: interviews, support tickets, analytics, sales calls. Count them.

Do not invent a persona. A persona without a source is fiction.

## 3. Evidence for the bet

| Claim | Evidence | Confidence |
|---|---|---|
| Users struggle with X | 12 of 15 interviews, 40% drop-off | V/S/A |
| They will pay for Y | 3 pre-orders, 9 stated intent | S |
| Z is feasible | Spike ran in 2 days | V |

Stated intent is weak evidence. A pre-order, a signed pilot, or a repeated behavior is stronger. Label the bet honestly.

## 4. PRD

- Problem and evidence.
- Goals and non-goals.
- User stories with acceptance criteria.
- Scope: must, should, won't.
- Success metric with a baseline and a target date.
- Risks and dependencies.
- Open questions with an owner.

Acceptance criteria are checkable: "a new user completes checkout in under 90 seconds on 3G" beats "the flow is smooth".

## 5. UX

- Map the flow before the screens: entry, decision, failure, recovery.
- Every screen has one primary action.
- States: empty, loading, error, success, partial. Design all five.
- Labels in the user's language, not internal jargon.
- Error messages say what happened and what to do next.
- Accessibility: contrast, focus order, keyboard, labels, alt text, target size.
- Test with five users before polishing; a usability problem is cheaper to find than to fix.

## 6. Marketing

- One audience, one promise, one proof.
- The claim matches what the product does today, not the roadmap.
- Substantiate superlatives: "#1" needs a source and a date.
- Price, fee, and terms are visible before the commitment.
- Testimonials need permission and a real name or a stated anonymization.
- A/B tests: one variable, a pre-registered metric, a sample size that can detect the effect.
- Do not manufacture urgency or scarcity that is not real.

## 7. Experiments

- Hypothesis, metric, guardrail metric, sample, duration.
- Randomize at the right unit; avoid contamination.
- Pre-register the analysis; peeking inflates false positives.
- Report the effect and the interval, not only the winner.
- A flat result is a result; say what it rules out.

## 8. Failure modes

| Failure | Symptom |
|---|---|
| Solution in search of a problem | The doc starts with the feature |
| Fake persona | Demographics with no behavior |
| Vanity metric | Downloads, impressions, sign-ups |
| Unfalsifiable goal | "Delight users" |
| Scope creep | Must-have list grows every week |
| Missing states | Only the happy path designed |
| Unsupported superlative | "Best-in-class" with no source |
| Dark pattern | Hidden fee, fake urgency |
| Test without power | "No significant difference" from 200 users |
| Roadmap as evidence | A promise cited as a capability |

## 9. Delivery checks

- [ ] The decision is stated in one sentence.
- [ ] User, job, and workaround named with evidence.
- [ ] Success metric has a baseline and a date.
- [ ] Acceptance criteria are checkable.
- [ ] Empty, loading, error, and success states designed.
- [ ] Accessibility checked.
- [ ] Every marketing claim is substantiated.
- [ ] Experiments have a metric, a sample, and a guardrail.
