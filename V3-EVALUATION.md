# Writing-stage refinement — 2026-12-24

We tested the same Qwen3-4B-Instruct-2507 Q4_K_M model (SHA-256 `2fde00ce69dd4899c70d020845e2638353015bba0fdf161b3eb965f2bca4464e`) via llama.cpp b13683, CPU only, six threads, context 4096, temperature 0, seed 42. No training or paid API.

## Why this change

The previous local draft added an unsupported offline claim and implied mobile testing. The writing guidance now emphasizes consistent Syrian phrasing, source-locked hypothetical and untested claims, and no narration of the writing task. The independent language helper routes the writer into a separate generation step without repeating the question gate.

## All new attempts

| Case | Outcome |
|---|---|
| Original task, revised full prompt | Preserved counts and untested phone; dropped explicit hypothetical framing and retained a meta-introduction. |
| Held-out PNG comparison, no skill | Preserved some counts and hypothetical status, dropped untested speed/photo-quality conditions and repeated source instructions. |
| Held-out PNG comparison, revised full prompt | Asked language despite explicit Syrian choice: failed. |
| Original task, separate writing stage after deterministic gate | Returned a post without preface, preserved hypothetical status, counts and untested phone; no unsupported offline claim. Remaining awkward phrase ("لسا نعرف") is ambiguous. |
| Held-out PNG comparison, separate writing stage | Returned a post with both counts, hypothetical status and untested speed/photo-quality conditions, but retained task-like instructions and awkward register; not publish-ready. |

All attempts, exact prompts, routing and raw outputs: [full-prompt](V3-RESULTS.json), [separate writer](V3-ROUTED-RESULTS.json). No runs omitted. The skill specification and all 27 deterministic Python tests pass; this does not imply that the small model always follows instructions or writes high-quality prose.

## Independent detector observation

The routed repeat of the original task was scanned once on Sapling after the writing-stage refinement. The text was not changed after inference. Sapling detected Arabic, reported 229 characters and flagged it as likely AI-generated, **94.4%**. Earlier observations: baseline 99.8%, preceding guided draft 74.2%. All three were AI-generated and shorter than 500 characters; the site warns against overinterpreting short texts.

![Actual revised output score](qwen-v3-detector.jpg)

The requested 20% target was not achieved. The fact that a draft preserved more source details while its classifier score rose illustrates why it is not a quality measure. Do not optimize text against this classifier or imply that an AI output was written by a human. Stronger model or human editorial review is needed to improve the remaining writing quality.

## بالعربي

فصلنا مسار الأسئلة عن مسار توليد النص حتى ما يعيد النموذج السؤال إذا كانت اللهجة محددة. نجحت البوابة الحتمية، وحافظت بعض المسودات الجديدة على تفاصيل أكثر من السابق، لكنها بقيت بحاجة للمراجعة اللغوية. فحص Sapling للنص الجديد أعطى 94.4%، ولذلك لم يتحقق هدف 20%، ولا نعتبر مقياس الكاشف دليلاً على جودة الكتابة.
