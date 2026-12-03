import unittest

from summarizer import summarize


class SummarizeTests(unittest.TestCase):
    def test_selects_relevant_sentences_and_preserves_original_order(self):
        text = (
            "The team studied marine ecosystems. "
            "The report describes a new payroll process. "
            "Marine ecosystems support coastal communities and fisheries. "
            "The new schedule begins next month."
        )

        result = summarize(text, summary_percent=50)

        self.assertEqual(
            result,
            "The team studied marine ecosystems. "
            "Marine ecosystems support coastal communities and fisheries.",
        )

    def test_returns_short_text_unchanged(self):
        self.assertEqual(summarize("A single sentence."), "A single sentence.")

    def test_handles_text_without_keywords(self):
        self.assertEqual(summarize("And or but. Nor yet so."), "And or but.")

    def test_rejects_invalid_summary_percentage(self):
        with self.assertRaises(ValueError):
            summarize("One. Two.", 0)


if __name__ == "__main__":
    unittest.main()
