"""Evaluation script for the sentiment analysis mini project."""

from __future__ import annotations

from typing import Any

import pytest
from tabulate import tabulate

from sentiment_analyzer import SentimentAnalyzer, ValidationError


TEST_CASES: list[dict[str, str]] = [
    {
        "sentence": "I absolutely loved the product and would recommend it to everyone.",
        "expected": "Positive",
    },
    {
        "sentence": "The customer service was helpful and friendly.",
        "expected": "Positive",
    },
    {
        "sentence": "This experience exceeded my expectations.",
        "expected": "Positive",
    },
    {
        "sentence": "The app is easy to use and works very well.",
        "expected": "Positive",
    },
    {
        "sentence": "I am very disappointed with the quality of this item.",
        "expected": "Negative",
    },
    {
        "sentence": "The service was slow and the staff was rude.",
        "expected": "Negative",
    },
    {
        "sentence": "This product broke after one day of use.",
        "expected": "Negative",
    },
    {
        "sentence": "The experience was frustrating and unpleasant.",
        "expected": "Negative",
    },
    {
        "sentence": "The package arrived on Tuesday.",
        "expected": "Neutral",
    },
    {
        "sentence": "The meeting is scheduled for 3 PM.",
        "expected": "Neutral",
    },
    {
        "sentence": "This phone has a six-inch screen.",
        "expected": "Neutral",
    },
    {
        "sentence": "The document contains five sections.",
        "expected": "Neutral",
    },
]


def classify_result(expected: str, predicted: str, polarity: float) -> str:
    """Classify a prediction as correct, incorrect, or uncertain."""
    if expected == predicted:
        return "Correct"
    if abs(polarity) <= 0.15:
        return "Uncertain"
    return "Incorrect"


def evaluate() -> dict[str, Any]:
    """Run the evaluation set and print a formatted summary."""
    analyzer = SentimentAnalyzer()
    rows: list[list[Any]] = []
    correct_predictions = 0

    for case in TEST_CASES:
        result = analyzer.analyze(case["sentence"])
        predicted = str(result["sentiment"])
        polarity = float(result["polarity"])
        outcome = classify_result(case["expected"], predicted, polarity)

        if predicted == case["expected"]:
            correct_predictions += 1

        rows.append(
            [
                case["sentence"],
                case["expected"],
                predicted,
                f"{polarity:.2f}",
                outcome,
            ]
        )

    accuracy = correct_predictions / len(TEST_CASES)

    print("Sentiment Analysis Evaluation")
    print("=" * 110)
    print(
        tabulate(
            rows,
            headers=["Sentence", "Expected", "Predicted", "Polarity", "Result"],
            tablefmt="grid",
            maxcolwidths=[45, 10, 10, 10, 12],
        )
    )
    print("\nSummary")
    print("-" * 40)
    print(f"Total sentences : {len(TEST_CASES)}")
    print(f"Correct          : {correct_predictions}")
    print(f"Accuracy         : {accuracy:.2%}")

    return {
        "rows": rows,
        "accuracy": accuracy,
        "correct_predictions": correct_predictions,
        "total_sentences": len(TEST_CASES),
    }


def test_analyze_positive_sentence() -> None:
    """Verify that a clearly positive sentence is labeled correctly."""
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze("I love how smooth and helpful this app is.")
    assert result["sentiment"] == "Positive"


def test_empty_input_raises_validation_error() -> None:
    """Verify that empty input raises a validation error."""
    analyzer = SentimentAnalyzer()
    with pytest.raises(ValidationError, match="cannot be empty"):
        analyzer.analyze("")


def test_non_string_input_raises_validation_error() -> None:
    """Verify that non-string input raises a validation error."""
    analyzer = SentimentAnalyzer()
    with pytest.raises(ValidationError, match="must be a string"):
        analyzer.analyze(123)


if __name__ == "__main__":
    evaluate()
