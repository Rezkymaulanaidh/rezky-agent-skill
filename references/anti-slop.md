# Anti-slop

Fallback for prose quality when `humanizer` is not installed. When `humanizer` is loaded, it owns the rewrite; this file only supplies the four tests and the examples.

## 1. Four tests per paragraph

1. **Relocation.** Could this paragraph sit in a different document with only the noun changed? If yes, it says nothing about this one.
2. **Mechanism.** Does it name the causal path, or only assert the outcome? "Adoption rose because the fee was removed" is a mechanism; "adoption rose significantly" is a mood.
3. **Deletion.** Delete the paragraph. Does the argument lose anything? If not, it was padding.
4. **Number.** Does it contain a figure, a range, or the word "unquantified" with a reason? A claim without a quantity is usually a claim without a fact.

## 2. Shapes to cut

| Shape | Tell | Fix |
|---|---|---|
| Not-X-but-Y | "It is not a tool, it is a philosophy" | State Y directly |
| Triad padding | Three adjectives or three clauses for rhythm | Keep the one that carries meaning |
| One-line closer | A short sentence after the point, for drama | Delete it |
| Bold-label bullets | "**Speed:** fast" in every bullet | Write a sentence, or a table |
| Heading echo | The first line repeats the heading | Start with the claim |
| Stakes inflation | "In today's rapidly changing world" | Name the specific change |
| Hedge stacking | "It could potentially be argued that perhaps" | One hedge, or none |
| False balance | "Both sides have merit" with unequal evidence | State the weight |
| Summary conclusion | "In conclusion, we have discussed..." | End on the consequence |
| Empty transition | "Furthermore, moreover, additionally" in every line | Order the ideas; drop the glue |
| Adjective chain | "robust, scalable, seamless, powerful" | One measurable property |
| Chat residue | "Great question", "I hope this helps" | Delete |

## 3. Specificity upgrades

| Vague | Specific |
|---|---|
| "significantly faster" | "38% faster on the 10k-row benchmark, one run" |
| "many users" | "62 of 104 surveyed users" |
| "recently" | "in the March 2026 release" |
| "best practice" | "the method the standard requires, clause 7.2" |
| "secure" | "parameterized queries; no secret in the repo" |
| "scalable" | "handles 10k requests per minute in the load test" |
| "user-friendly" | "a first-time user completes the task in three clicks" |

If you do not have the number, write "unquantified" and say what would measure it. Do not invent a figure to sound specific.

## 4. Voice

- Match the user's register when they gave a sample. A thesis chapter and a client memo are not the same voice.
- Prefer the concrete subject and the active verb: "The parser rejects empty input" over "Empty input is rejected by the parser".
- Vary sentence length; a page of identical rhythms reads as generated.
- Keep technical terms the field uses. Do not simplify "heteroskedasticity" to "uneven spread" in a paper for economists.
- Keep the author's terminology when editing someone else's text, even if you would phrase it differently.

## 5. Do not overcorrect

- Not every long sentence is slop.
- Not every adverb is filler; "only" and "never" change meaning.
- Not every list is lazy; a list of steps is the right form.
- Not every em dash is a tell; a pair of dashes can be the clearest punctuation in the sentence.
- Do not add numbers, names, or citations to make a sentence concrete. Specificity must come from the evidence.
- Do not flatten a legitimate hedge. "The evidence is mixed" is accurate; "the evidence proves" is a lie.

## 6. File mode

When rewriting a file:

- Change prose only. Leave code, commands, paths, YAML keys, data values, and link targets alone.
- Preserve heading structure and anchors unless the task includes restructuring.
- Keep the original language.
- If a rewrite would drop a number, date, citation, or ranking, stop and restore it.
- Show the diff for any file longer than a paragraph; silent rewrites hide damage.

## 7. Checklist

- [ ] Each paragraph passes relocation, mechanism, deletion, and number.
- [ ] No shape from the table survives.
- [ ] Every claim that sounds specific has a source or is marked unquantified.
- [ ] No invented detail.
- [ ] Code, data, and link targets unchanged.
- [ ] The voice matches the artifact and the user.
