
"""
Context Sentinel
Rule-based conversational contradiction detector.
"""


class ContextSentinel:

    def __init__(self):
        self.context = {}
        self.contradictions = []

    def process_message(self, role, key, value, message_id):

        if role == "user":
            self.context[key] = {
                "value": value,
                "message_id": message_id
            }

        elif role == "assistant":

            if key in self.context:

                original = self.context[key]

                if original["value"] != value:

                    contradiction = {
                        "type": "context_contradiction",
                        "key": key,
                        "expected": original["value"],
                        "received": value,
                        "source_message": original["message_id"],
                        "error_message": message_id
                    }

                    self.contradictions.append(contradiction)

    def get_report(self):
        return {
            "total_contradictions": len(self.contradictions),
            "contradictions": self.contradictions
        }
