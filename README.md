# ZoZoPeak Natural Writing

An original, dependency-free agent skill for precise, natural English and Arabic revision. It improves readability, preserves commitments, and supports formal Arabic and Syrian conversational writing. It is not a detector bypass or an automatic publisher.

- `SKILL.md` — agent instructions
- `LANGUAGE.md` — regional register and examples
- `audit.py` — local read-only lexical checks
- `test_audit.py` — runnable regression tests
- `TESTS.md` — editorial acceptance fixtures
- `REFERENCES.md` — research provenance and limits
- [Arabic guide](README.ar.md)

To use, copy this folder into the skills directory supported by your agent, or give your agent the SKILL.md directly. Example: "Use zozopeak-natural-writing in Natural mode; revise my draft in Syrian Arabic, preserve the links, and return only the draft." Requires no API key. The optional checker uses Python 3. Run `python3 -m unittest -v test_audit.py` from the folder. No network access is needed.

Created independently from public feature descriptions; no Agensi skill files were retrieved, reproduced or modified. See REFERENCES.md.

## Real Gemini comparison

Three fresh temporary chats, same Facebook-post task, Gemini's free Adaptive mode (underlying routing not exposed). The skill was supplied as text, not installed. The first skill trial kept the facts but remained formal. We added explicit social-post guidance then retested.

| Without the skill | With the revised skill |
|---|---|
| ![Actual baseline Gemini response](gemini-before.jpg) | ![Actual revised-skill Gemini response](gemini-after.jpg) |

Read [GEMINI-EVALUATION.md](GEMINI-EVALUATION.md) for exact setup and limitations, [all three outputs](gemini-results.json), and the [first skill trial](gemini-first-skill.jpg). This small qualitative comparison is not a general model benchmark; the revised result missed the 70-word minimum by one word. Nothing was posted to Facebook.

MIT-licensed original project by ZoZoPeak.
