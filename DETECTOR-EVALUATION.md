# External detector observation — December 24, 2026

The two exact previously recorded Qwen3-4B-Instruct-2507 raw outputs (baseline-initial and skill-final-syrian in [LOCAL-EVALUATION.json](LOCAL-EVALUATION.json)) were submitted once each to [Sapling AI Detector](https://sapling.ai/ai-content-detector). Both are known AI-generated text. We did not rewrite, rescan or select variants to influence the result.

| Condition | AI-detection score | Detector classification | Characters reported |
|---|---:|---|---:|
| Without skill | 99.8% | Likely AI-generated | 306 |
| With skill | 74.2% | Likely AI-generated | 291 |

The website reported Arabic detection and used its multilingual model. Its own interface warns that short texts under 500 characters are more often misread. The site normalizes entered whitespace; character counts are those shown by the service. No claim about human authorship, reliability, quality improvement, or general detector evasion can be made from these two samples. Both contain errors documented in LOCAL-EVALUATION.md. The purpose of the skill is natural, clear and fact-preserving writing, not misleading readers about origin.

## Without skill
![Actual Sapling baseline result](qwen-before.jpg)

## With skill
![Actual Sapling guided result](qwen-after.jpg)

## بالعربي

النصّان مولّدان بالذكاء الاصطناعي. فحصناهما على Sapling كما خرجا من النموذج دون تعديل بعد الفحص. صنّف الموقع كلا النصين على أنهما كتابة AI، وأظهر تحذيراً من انخفاض موثوقية فحص النصوص الأقصر من 500 حرف. النسب ليست مقياساً لجودة الكتابة أو إثباتاً لهوية الكاتب.

## Follow-up observation

The later refinement produced a routed draft with better preservation of source facts but an imperfect phrase. Sapling classified it as likely AI-generated (94.4%, 229 characters). See [the complete report](V3-EVALUATION.md) and [actual screenshot](qwen-v3-detector.jpg). The 20% requested target was not reached.
