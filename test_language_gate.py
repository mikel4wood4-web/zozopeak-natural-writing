import unittest
from language_gate import decide, LANGUAGE_QUESTION, REGISTER_QUESTION, TOPIC_QUESTION

class LanguageGateTests(unittest.TestCase):
    def test_no_language(self):
        self.assertEqual(decide()["question"], LANGUAGE_QUESTION)
    def test_no_language_known_topic(self):
        self.assertEqual(decide(topic_known=True)["stage"], "language")
    def test_arabic_unspecified(self):
        self.assertEqual(decide("arabic", topic_known=True)["question"], REGISTER_QUESTION)
    def test_arabic_stage_before_topic(self):
        self.assertEqual(decide("arabic")["stage"], "register")
    def test_english_skips_register(self):
        self.assertEqual(decide("english", topic_known=True)["stage"], "draft")
    def test_english_missing_topic(self):
        self.assertEqual(decide("english")["question"], TOPIC_QUESTION)
    def test_msa_direct(self):
        self.assertEqual(decide("arabic", "msa", True)["register"], "msa")
    def test_syria_direct(self):
        self.assertEqual(decide("arabic", "syrian", True)["stage"], "draft")
    def test_other_dialect(self):
        self.assertEqual(decide("arabic", "other", True)["register"], "other")
    def test_missing_topic_after_register(self):
        self.assertEqual(decide("arabic", "syrian")["stage"], "topic")
    def test_repeat_avoidance(self):
        for language, register in [("english","unknown"),("arabic","syrian"),("arabic","msa")]:
            self.assertNotIn("question", decide(language, register, True))
    def test_other_language(self):
        self.assertEqual(decide("other", "unknown", True)["stage"], "draft")

if __name__ == "__main__":
    unittest.main()
