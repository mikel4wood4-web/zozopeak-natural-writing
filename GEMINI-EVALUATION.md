# Gemini trial — Arabic Facebook post (2026-12-24)

The task, exact model output for each trial and all screenshots are included. All three sessions used Gemini's free Adaptive setting. The underlying model routing, temperature and version are unknown. Each was a new temporary chat without preceding messages. In trial B/C the package instructions were pasted as text, with LANGUAGE.md, before the identical task. No marketplace skill or private user data was sent. No automatic installation or Facebook publication. Images are direct cropped browser screenshots; unrelated interface and account data omitted.

| Criterion | A: no skill | B: first skill | C: revised skill |
|---|---|---|---|
| Word count, whitespace split; requested 70–100 | 72 PASS | 78 PASS | 69 FAIL (one short) |
| Exact 8/8 synthetic Python tests and no direct Excel test | Retained | Retained | Retained |
| UTF-8/BOM caveat, no magical recovery from replacement | Retained | Retained | Retained |
| Reader-appropriate opening | Formal experiment lead | Formal experiment lead | More conversational problem-first opening |
| Clear call to action | Yes | Yes | Yes |
| Claims or guarantees newly invented | No material extra claim observed | Added generic caution | Awkward "UTF-8 mixes with Excel"; not a precise technical explanation |

A and B are both acceptable at a factual level; B is not decisively better. C demonstrates a more social-oriented opening but its word count narrowly fails and the language should be reviewed before use. The change in SKILL.md was motivated by A/B's similar formal starts: a specific reader-centered opening, straightforward conversational Arabic when appropriate, and a word-count reminder. These are editorial guidance, not a detector strategy. We tested once per condition, with a single prompt, adaptive routing and no blinded reviewers; variation can be due to randomness. We do not claim statistical or universal improvement. The independent local audit script has 15 passing tests; that is separate from Gemini's writing quality.

- A: [actual screenshot](gemini-before.jpg)
- B: [actual screenshot](gemini-first-skill.jpg)
- C: [actual screenshot](gemini-after.jpg)
- [Exact prompt and outputs](gemini-results.json)

## Reproduction

Start a fresh Gemini chat; paste the task in gemini-results.json. Start a separate fresh chat using the same mode; prepend the contents of SKILL.md and LANGUAGE.md and request only the same post. Trial B used SKILL.md before the added Social posts section; C uses the current version. Compare fact preservation, register and length independently. Test only on synthetic or authorized text. Do not send posts to Facebook as part of the experiment.
