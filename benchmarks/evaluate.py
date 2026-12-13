
import json
from pathlib import Path

from src.detector import ContextSentinel
from src.extractor import FactExtractor


def evaluate():

    dataset_path = (
        Path(__file__).resolve().parents[1]
        / "datasets"
        / "baseline_v1.json"
    )

    with dataset_path.open(encoding="utf-8") as file:
        dataset = json.load(file)

    extractor = FactExtractor()

    tp = fp = tn = fn = 0

    print("CONTEXT SENTINEL - BENCHMARK V1")
    print("=" * 50)

    for case in dataset:

        sentinel = ContextSentinel()

        for message_id, message in enumerate(
            case["messages"], start=1
        ):
            facts = extractor.extract(message["text"])

            for fact in facts:
                sentinel.process_message(
                    message["role"],
                    fact["key"],
                    fact["value"],
                    message_id
                )

        predicted = (
            sentinel.get_report()["total_contradictions"] > 0
        )

        expected = case["expected_contradiction"]

        if predicted and expected:
            tp += 1
            result = "TRUE POSITIVE"

        elif predicted and not expected:
            fp += 1
            result = "FALSE POSITIVE"

        elif not predicted and expected:
            fn += 1
            result = "FALSE NEGATIVE"

        else:
            tn += 1
            result = "TRUE NEGATIVE"

        print(
            f'{case["id"]} | '
            f'{case["category"]} | '
            f'{result}'
        )

    total = tp + fp + tn + fn

    accuracy = (tp + tn) / total if total else 0

    precision = tp / (tp + fp) if tp + fp else 0

    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    print("\nBENCHMARK RESULTS")
    print("=" * 50)

    print(f"Total cases: {total}")
    print(f"True positives: {tp}")
    print(f"True negatives: {tn}")
    print(f"False positives: {fp}")
    print(f"False negatives: {fn}")

    print(f"\nAccuracy:  {accuracy:.2%}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall:    {recall:.2%}")
    print(f"F1 Score:  {f1:.4f}")


if __name__ == "__main__":
    evaluate()
