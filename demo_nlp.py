
import json

from src.detector import ContextSentinel
from src.extractor import FactExtractor


sentinel = ContextSentinel()
extractor = FactExtractor()

conversation = [
    {
        "id": 1,
        "role": "user",
        "text": "Mi presupuesto es de 10000 pesos."
    },
    {
        "id": 2,
        "role": "assistant",
        "text": "Tu presupuesto es de 10000 pesos."
    },
    {
        "id": 3,
        "role": "assistant",
        "text": "Tu presupuesto es de 25000 pesos."
    }
]

for message in conversation:

    facts = extractor.extract(message["text"])

    print(f'\nMessage {message["id"]}:')
    print(message["text"])
    print("Extracted facts:", facts)

    for fact in facts:

        sentinel.process_message(
            message["role"],
            fact["key"],
            fact["value"],
            message["id"]
        )

print("\nCONTEXT SENTINEL - NLP REPORT")

print(json.dumps(
    sentinel.get_report(),
    indent=4
))
