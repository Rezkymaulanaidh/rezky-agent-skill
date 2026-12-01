# Anti-Slop (fallback)

Read this only when `humanizer` is not loaded. When it is, `humanizer` owns the rewrite and this file exists to explain what RAS means by "specific" and to name the shapes that survive its pass.

Slop survives editing because it sounds acceptable. Blacklists fail because the next draft invents a variant. The durable defense is specificity: a sentence that carries information cannot be replaced by a generic one.

## 1. Four tests

Run on every paragraph during self-edit.

**Relocation.** Could the sentence move to another document on the same topic unchanged? If yes, it carries no information about this subject. Cut it or replace it with a specific.

**Mechanism.** For a causal claim, ask "how?". "The process improved retention" is a conclusion. "Signup now auto-connects the data source, which removes the step where new users stalled; 30-day retention rose from 41% to 58% after launch (no control group, so association)" names the pathway, the measure, and the limit of the evidence. If you cannot state the pathway, you do not understand the claim.

**Deletion.** Delete the sentence. If the paragraph means the same, it was decoration. Keep it deleted.

**Number.** Any comparative or quantitative adjective ("significant", "substantial", "rapid", "many") needs a number, a range, or a named comparison. If none exists, write "unquantified" and say why.

## 2. Shapes that survive a phrase-level pass

These reappear with new vocabulary, so a blacklist misses them.

| Pattern | Tell | Fix |
|---|---|---|
| Not-X-but-Y | "This is not about tools, it is about culture." | State the claim: "Tooling changes rarely survive unchanged incentive structures." |
| Triad padding | Three items where two suffice, the third for rhythm | Keep the two that differ; cut the echo |
| One-line closer | Punchy sentence ending every section, restating the point | Delete; let evidence end the section |
| Bold-label bullets | Every bullet opens with a bolded noun phrase | Write sentences, or use a table when genuinely tabular |
| Heading echo | First sentence after a heading restates it | Start with the finding |
| Stakes inflation | "Critical for success in today's landscape." | Name the consequence and who bears it |
| Hedge stacking | "It could potentially be argued that perhaps..." | One hedge or none; state confidence once |
| False balance | Two sides presented as equal when evidence is not | Weight by evidence quality and say why |
| Summary conclusion | Final paragraph repeats the introduction | End with the implication, open question, or next action |

## 3. Specificity upgrades

| Vague | Specific |
|---|---|
| "significantly improved performance" | "p95 latency fell from 840 ms to 210 ms on the same hardware" |
| "many users struggle with onboarding" | "38% of new accounts abandon setup before connecting a data source (n=1,204)" |
| "the library is widely used" | "14.2k GitHub stars, 2.1M weekly npm downloads" |
| "research shows that..." | "Smith et al. (2023, n=412) found..." |
| "best practices suggest" | "RFC 9110 section 9.3 requires..." |
| "in today's fast-paced environment" | delete |

## 4. Overcorrection guard

Plain writing is not slop. Do not invent numbers, do not remove hedging from genuine uncertainty, and do not turn every sentence into a bullet. Specificity means true detail, not decoration with digits. Numbers in this file's examples are illustrative; never reuse them in real work.

## 5. Handoff to humanizer

Give it the draft after Phase 3, so every material claim already carries a label and a locator. Facts that change between drafts waste its pass. When its rewrite drops a number, date, citation, or ranking, restore it and relabel the claim: a lost claim is a defect, not a style choice.