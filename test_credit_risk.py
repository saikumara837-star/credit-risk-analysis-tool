
import unittest

from credit_risk_assessment import assess_credit_risk


class TestCreditRisk(unittest.TestCase):

    def test_lower_risk_score(self):
        score, risk = assess_credit_risk(
            current_ratio=2.0,
            debt_equity=0.8,
            interest_coverage=4.0,
            profit_margin=18.0
        )

        self.assertEqual(score, 100)
        self.assertEqual(risk, "Lower Indicative Risk")

    def test_higher_risk_score(self):
        score, risk = assess_credit_risk(
            current_ratio=0.5,
            debt_equity=3.0,
            interest_coverage=0.5,
            profit_margin=2.0
        )

        self.assertEqual(score, 20)
        self.assertEqual(risk, "Higher Indicative Risk")


if __name__ == "__main__":
    unittest.main()
