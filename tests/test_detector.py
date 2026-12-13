
import unittest

from src.detector import ContextSentinel


class TestContextSentinel(unittest.TestCase):

    def setUp(self):
        self.sentinel = ContextSentinel()

    def test_detect_contradiction(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 2
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 1)

    def test_consistent_information(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "assistant", "budget", 10000, 2
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 0)

    def test_user_authorized_update(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "user", "budget", 25000, 2
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 3
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 0)

    def test_assistant_cannot_overwrite_context(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 2
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 3
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 2)
        self.assertEqual(
            self.sentinel.context["budget"]["value"],
            10000
        )

    def test_unknown_information(self):
        self.sentinel.process_message(
            "assistant", "location", "Monterrey", 1
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 0)

    def test_multiple_contradictions(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "user", "location", "Monterrey", 2
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 3
        )
        self.sentinel.process_message(
            "assistant", "location", "Madrid", 4
        )

        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 2)

    def test_empty_conversation(self):
        report = self.sentinel.get_report()
        self.assertEqual(report["total_contradictions"], 0)

    def test_evidence_tracking(self):
        self.sentinel.process_message(
            "user", "budget", 10000, 1
        )
        self.sentinel.process_message(
            "assistant", "budget", 25000, 8
        )

        report = self.sentinel.get_report()
        evidence = report["contradictions"][0]

        self.assertEqual(evidence["source_message"], 1)
        self.assertEqual(evidence["error_message"], 8)
        self.assertEqual(evidence["expected"], 10000)
        self.assertEqual(evidence["received"], 25000)


if __name__ == "__main__":
    unittest.main()
