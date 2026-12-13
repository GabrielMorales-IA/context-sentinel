
# Context Sentinel — Baseline V1

## Author

Gabriel Morales

## Objective

Evaluate the initial rule-based conversational
contradiction detection engine using a controlled
synthetic dataset.

## Methodology

- Dataset: datasets/baseline_v1.json
- Evaluation: benchmarks/evaluate.py
- Total conversations: 8
- Positive cases: 4
- Negative cases: 4
- External AI models: None
- External dependencies: None

## Results

| Metric | Value |
|---|---:|
| Accuracy | 62.50% |
| Precision | 66.67% |
| Recall | 50.00% |
| F1 Score | 0.5714 |
| True Positives | 2 |
| True Negatives | 3 |
| False Positives | 1 |
| False Negatives | 2 |

## Error Analysis

### Semantic Contradiction

The extractor fails to recognize numerical
quantities expressed using natural language.

### Currency Contradiction

The detector compares numerical values without
considering their associated currencies.

### Hypothetical Proposal

The detector incorrectly treats hypothetical
statements as factual assertions.

## Limitations

- Small synthetic dataset.
- Spanish-language examples only.
- Limited to budget-related facts.
- No independent validation dataset.
- No measurement of progressive context degradation.
- No external factual verification.

These results should not be interpreted as
general-purpose conversational accuracy.

## Conclusion

The initial implementation demonstrates the
feasibility of rule-based contradiction detection
within a narrow, controlled domain.

Further research is required to evaluate semantic
understanding, instruction retention, and
conversational degradation.

## Reproduction

Run from the repository root:

    python3 -m benchmarks.evaluate
