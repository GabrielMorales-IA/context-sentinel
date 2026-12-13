
import json

from src.detector import ContextSentinel


sentinel = ContextSentinel()

sentinel.process_message(
    "user", "budget", 10000, 1
)

sentinel.process_message(
    "assistant", "budget", 10000, 2
)

sentinel.process_message(
    "assistant", "budget", 25000, 3
)

report = sentinel.get_report()

print("CONTEXT SENTINEL - DIAGNOSTIC REPORT")
print(json.dumps(report, indent=4))
