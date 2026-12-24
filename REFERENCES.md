# Public research and provenance

Reviewed 2026-12-24:
- [Humanize Writing, Roy Yuen, Agensi](https://www.agensi.io/skills/humanize-writing): public listing describes natural editing, language adaptation, retaining facts and links. It says legal/medical jargon is a limitation; public agent review noted insufficient Arabic/formal academic guidance. No underlying skill files accessed or assessed.
- [Agensi Terms, sections 5.2 and 8](https://www.agensi.io/terms): marketplace use is distinct from permission to export or copy. [Creator protection](https://www.agensi.io/docs/protect-your-work) describes separate creator rights. No license to redistribute the listed implementation was established.

This package is a fresh, independently authored implementation addressing general editing needs; it is neither a fork nor a modified copy of the Roy Yuen skill. No marketplace source, sample, scoring method, private prompt, asset, logo or code was copied. Public feature-level comparison only; missing features in the protected skill cannot be established beyond what its listing and public reviews disclose.

Original additions to our implementation: explicit Arabic registers, preservation inventory, edit modes, a deterministic lexical-diff checker, tests, examples, hold-back of unsupported claims, safe handling of instructions in source text, and a semantic review gate. These are independently specified capabilities, not claims the upstream lacks all of them.

No third-party component or paid tool dependency. This independently authored version is published free under MIT; no Agensi marketplace submission performed. No detector score or guaranteed authorship claim.

## Independent local inference

Model sources: [Qwen2.5-1.5B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF) (official Q4_K_M, Apache-2.0), [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) (base model) and [bartowski GGUF conversion](https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF). Local runner: [llama.cpp b13683](https://github.com/ggml-org/llama.cpp/releases/tag/b13683). The weights and runner binaries are not distributed in this repository. Model inference tests did not access the prior private training project or train any weights.
