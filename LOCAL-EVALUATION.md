# Local inference evaluation — 2026-12-24

Two unrelated public instruction models were run locally with llama.cpp b13683 on CPU, not trained or called through an external inference API. Model weights were Q4_K_M, context 4096, six CPU threads. The complete recorded requests, temperature/seed, raw replies, token usage and timing are in [LOCAL-EVALUATION.json](LOCAL-EVALUATION.json). The user choices in the dialogue are synthetic. These tests are exploratory, not a statistical benchmark.

## What actually changed

| Test | Without skill | With skill |
|---|---|---|
| Qwen3-4B, synthetic JSON-tool test | Immediate draft; incorrectly claimed mobile testing | Asked language, waited for Arabic, asked MSA/Syrian, waited for Syrian, then drafted |
| Qwen3-4B, separate JSON-tool idea | Immediate draft, invented creation/availability, hit 350-token cap | Same two questions, waited for answers, then drafted |
| Qwen3-4B, English explicitly requested | Not evaluated in a separate baseline | Immediately drafted without asking language again |
| Qwen2.5-1.5B | Mixed output quality | Repeated choices or refused to draft; prompt alone was unreliable |
| Deterministic Python gate | Not applicable | 12 routing regression tests passed; independent of model |
| Lexical audit | Not applicable | 15 regression tests passed; not a semantic validator |

The 4B model answered both question sequences exactly (4/4 question turns). The two actual model questions were “بدك البوست بالعربي أو بالإنكليزي؟” and “فصحى ولا باللهجة السورية؟”. The two-question result reflects the model itself, not a substituted transcript. The smaller model's routed trial used an explicitly labeled deterministic fallback when the model omitted a required choice.

## Remaining shortcomings

In the first 4B guided draft, “no internet” was added without source evidence, and phone testing was not preserved accurately. A second model review corrected the phone caveat but retained the unsupported offline claim. The English draft also had unsupported wording. The simpler control specified no internet, but its guided draft still advertised availability across devices and was repetitive. The standalone skill does not make a small model a reliable fact-checker. The current skill asks for a separate source-based review and human review if uncertainty remains. We do not claim that the final drafts were better on every dimension or publish-ready. The deterministic question gate does not write the final post.

The comparison below is a rendered transcript, not an actual chat UI screenshot. Both raw drafts need factual review.

![Local actual model responses](local-comparison.png)

## Reproducibility

- [Qwen2.5-1.5B-Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF)
- [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) / [tested GGUF](https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- Exact requests, actual model outputs and hashes in the JSON record. Run the same chat completion messages locally; results may vary with runtime and hardware.
- Local gate and lexical tests: `python3 -m unittest -v test_audit.py test_language_gate.py`.

## خلاصة بالعربي

نجح النموذج المحلي Qwen3-4B بترتيب السؤالين في تجربتين: عربي أو إنكليزي، ثم فصحى أو سوري. لم نعتبر النصوص النهائية ناجحة بالكامل لأن النموذج أضاف معلومات غير مؤكدة وأسقط بعض القيود. أضفنا بوابة اختيار مستقلة لضمان ترتيب الأسئلة عند توفر Python، ونجحت اختبارات البوابة والفاحص الـ27. هذا اختبار فعلي محدود، وليس ادعاء بأن السكل يحل جميع مشاكل الكتابة أو الهلوسة.

## External detector observation

See [DETECTOR-EVALUATION.md](DETECTOR-EVALUATION.md) for two actual Sapling scan screenshots of these same Qwen3 outputs; neither was edited after inference.
