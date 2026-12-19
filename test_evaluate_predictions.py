import unittest

from evaluate_predictions import evaluate_predictions_chartqapro


class ChartQAProScoringTest(unittest.TestCase):
    def score(self, question_type, answer, prediction):
        row = {
            "Question Type": question_type,
            "Answer": [answer],
            "Year": ["NO"],
            "prediction": prediction,
        }
        return evaluate_predictions_chartqapro([row])["Overall"]

    def test_fact_checking_rejects_negated_answer(self):
        self.assertEqual(self.score("Fact Checking", "False", "Not false"), 0)

    def test_multiple_choice_rejects_opposite_of_unanswerable(self):
        self.assertEqual(
            self.score("Multi Choice", "Unanswerable", "Answerable"), 0
        )

    def test_exact_answers_keep_full_credit(self):
        for kind, answer in [
            ("Fact Checking", "False"),
            ("Multi Choice", "Unanswerable"),
        ]:
            with self.subTest(kind=kind):
                self.assertEqual(self.score(kind, answer, answer), 1)

    def test_factoid_keeps_partial_credit(self):
        self.assertAlmostEqual(self.score("Factoid", "Female", "Females"), 6 / 7)


if __name__ == "__main__":
    unittest.main()
