# ZoZoPeak Natural Writing

> **Status: experimental — not production-ready.** The deterministic language gate works. The tested small models still made factual and stylistic errors, and the requested detector threshold was not reached. Review any draft before use. [All measured results](CROSS-MODEL-EVALUATION.md).

An experimental, dependency-free agent skill for Arabic and English drafting, register selection and factual review. Its goal is more natural, useful writing; current model evaluation does not establish reliable prose improvement. It is not a detector bypass or an automatic publisher.

- `SKILL.md` — agent instructions
- `LANGUAGE.md` — regional register and examples
- `audit.py` — local read-only lexical checks
- `test_audit.py` — lexical regression tests
- `language_gate.py` / `test_language_gate.py` — deterministic language/register selection and tests
- `TESTS.md` — editorial acceptance fixtures
- `REFERENCES.md` — research provenance and limits
- [Arabic guide](README.ar.md)

To use, copy this folder into the skills directory supported by your agent, or give your agent the SKILL.md directly. Example: "Use zozopeak-natural-writing in Natural mode; revise my draft in Syrian Arabic, preserve the links, and return only the draft." Requires no API key. The optional checker uses Python 3. Run `python3 -m unittest -v test_audit.py test_language_gate.py` from the folder. No network access is needed.

Created independently from public feature descriptions; no Agensi skill files were retrieved, reproduced or modified. See REFERENCES.md.

## Our interactive language workflow

Asked to write a Facebook post without specifying its output language? The agent asks **Arabic or English?** If Arabic is selected, it asks **MSA or Syrian dialect?** It waits for each answer, then writes in the selected style. It skips choices already provided. Other dialects are supported when explicitly chosen.

This logic is part of SKILL.md. Agents with Python can invoke a read-only helper to reliably route the conversation, even when small local models would otherwise repeat questions:

```bash
python3 language_gate.py --topic-known
python3 language_gate.py --language arabic --topic-known
python3 language_gate.py --language arabic --register syrian --topic-known
```

The first two calls return one question; the final one returns `stage=draft`. The helper is not the LLM and does not generate a post; it only decides the next stage. The writing model then receives the selected register.

## Actual local-model comparison

Tested on CPU using Qwen3-4B-Instruct-2507 (4-bit), independent of Gemini. Two separate tasks both produced the requested language question and then the Syrian/MSA question in the correct order. Prose quality is not guaranteed: both baseline and guided drafts still contain factual or stylistic errors.

![Actual local inference comparison, rendered from transcript](local-comparison.png)

[Method, observed failures and results](LOCAL-EVALUATION.md) · [Raw requests and replies](LOCAL-EVALUATION.json)

## Real Gemini comparison

Three fresh temporary chats, same Facebook-post task, Gemini's free Adaptive mode (underlying routing not exposed). The skill was supplied as text, not installed. The first skill trial kept the facts but remained formal. We added explicit social-post guidance then retested.

| Without the skill | With the revised skill |
|---|---|
| ![Actual baseline Gemini response](gemini-before.jpg) | ![Actual revised-skill Gemini response](gemini-after.jpg) |

Read [GEMINI-EVALUATION.md](GEMINI-EVALUATION.md) for exact setup and limitations, [all three outputs](gemini-results.json), and the [first skill trial](gemini-first-skill.jpg). This small qualitative comparison is not a general model benchmark; the revised result missed the 70-word minimum by one word. Nothing was posted to Facebook.

MIT-licensed original project by ZoZoPeak.

## Independent detector snapshot (limited)

We submitted the exact two previously recorded local Qwen drafts to Sapling’s Arabic-capable detector. [See both screenshots and limitations](DETECTOR-EVALUATION.md). Both were flagged as AI-generated. Detector scores are not measures of writing quality or proof of authorship.

## Writing-stage refinement

The experimental refinement separates the language gate from the writer and adds stronger source-fidelity and Syrian register guidance. [All new model trials and detector observation](V3-EVALUATION.md). Small-model prose remains imperfect; detector scores are not acceptance criteria.

## Cross-model comparison

[Gemma, Phi, Gemini and Qwen results](CROSS-MODEL-EVALUATION.md), including actual detector screenshots and all observed failures.
