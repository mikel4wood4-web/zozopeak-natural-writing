"""Deterministic language/register gate for the writing skill; no I/O except JSON stdout."""
import argparse
import json

LANGUAGE_QUESTION = "بدك البوست بالعربي أو بالإنكليزي؟"
REGISTER_QUESTION = "فصحى ولا باللهجة السورية؟"
TOPIC_QUESTION = "عن شو بدك البوست؟"

def decide(language="unknown", register="unknown", topic_known=False):
    """Arguments must represent explicit choices, not inferred from request language."""
    if language == "unknown":
        return {"stage": "language", "question": LANGUAGE_QUESTION}
    if language == "arabic" and register == "unknown":
        return {"stage": "register", "question": REGISTER_QUESTION}
    if not topic_known:
        return {"stage": "topic", "question": TOPIC_QUESTION}
    return {"stage": "draft", "language": language, "register": register}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=["unknown", "arabic", "english", "other"], default="unknown")
    parser.add_argument("--register", choices=["unknown", "msa", "syrian", "other"], default="unknown")
    parser.add_argument("--topic-known", action="store_true")
    args = parser.parse_args()
    print(json.dumps(decide(args.language, args.register, args.topic_known), ensure_ascii=False))

if __name__ == "__main__":
    main()
