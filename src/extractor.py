
"""
Context Sentinel
Rule-based natural language fact extractor.
"""

import re


class FactExtractor:

    def __init__(self):
        self.patterns = {
            "budget": re.compile(
                r"(?:mi|tu|el)\s+presupuesto\s+es"
                r"(?:\s+de)?\s+\$?\s*(\d+)"
                r"(?![\d.,])",
                re.IGNORECASE
            )
        }

    def extract(self, text):
        facts = []

        for key, pattern in self.patterns.items():

            for match in pattern.finditer(text):

                facts.append({
                    "key": key,
                    "value": int(match.group(1)),
                    "evidence": match.group(0)
                })

        return facts
