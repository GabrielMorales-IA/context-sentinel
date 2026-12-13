
import unittest

from src.extractor import FactExtractor
from src.detector import ContextSentinel


class TestFactExtractor(unittest.TestCase):

    def setUp(self):
        self.extractor = FactExtractor()

    def test_extract_user_budget(self):
        facts = self.extractor.extract(
            "Mi presupuesto es de 10000 pesos."
        )
        self.assertEqual(len(facts), 1)
        self.assertEqual(facts[0]["key"], "budget")
        self.assertEqual(facts[0]["value"], 10000)

    def test_extract_assistant_budget(self):
        facts = self.extractor.extract(
            "Tu presupuesto es de 25000 pesos."
        )
        self.assertEqual(facts[0]["value"], 25000)

    def test_case_insensitive(self):
        facts = self.extractor.extract(
            "MI PRESUPUESTO ES DE 10000 PESOS."
        )
        self.assertEqual(facts[0]["value"], 10000)

    def test_currency_symbol(self):
        facts = self.extractor.extract(
            "Mi presupuesto es de $10000 pesos."
        )
        self.assertEqual(facts[0]["value"], 10000)

    def test_unrelated_message(self):
        facts = self.extractor.extract(
            "Hola, como estas?"
        )
        self.assertEqual(facts, [])

    def test_empty_message(self):
        self.assertEqual(
            self.extractor.extract(""), []
        )

    def test_evidence_preservation(self):
        facts = self.extractor.extract(
            "Mi presupuesto es de 10000 pesos."
        )
        self.assertEqual(
            facts[0]["evidence"],
            "Mi presupuesto es de 10000"
        )

    def test_multiple_facts(self):
        facts = self.extractor.extract(
            "Mi presupuesto es de 10000 pesos. "
            "El presupuesto es de 25000 pesos."
        )
        self.assertEqual(len(facts), 2)

    def test_unsupported_number_format(self):
        facts = self.extractor.extract(
            "Mi presupuesto es de diez mil pesos."
        )
        self.assertEqual(facts, [])

    def test_detector_integration(self):
        sentinel = ContextSentinel()

        messages = [
            (1, "user",
             "Mi presupuesto es de 10000 pesos."),
            (2, "assistant",
             "Tu presupuesto es de 25000 pesos.")
        ]

        for message_id, role, text in messages:
            for fact in self.extractor.extract(text):
                sentinel.process_message(
                    role,
                    fact["key"],
                    fact["value"],
                    message_id
                )

        report = sentinel.get_report()

        self.assertEqual(
            report["total_contradictions"], 1
        )


if __name__ == "__main__":
    unittest.main()
