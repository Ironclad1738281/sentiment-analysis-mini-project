"""Interactive demo for the sentiment analysis mini project."""

from __future__ import annotations

from sentiment_analyzer import SentimentAnalyzer, ValidationError


def print_result(result: dict[str, object]) -> None:
    """Print a formatted sentiment analysis result."""
    print("\nAnalysis Result")
    print("-" * 40)
    print(f"Input        : {result['input']}")
    print(f"Sentiment    : {result['sentiment']}")
    print(f"Polarity     : {result['polarity']}")
    print(f"Subjectivity : {result['subjectivity']}")


def main() -> None:
    """Run a simple terminal demo for interview recording."""
    analyzer = SentimentAnalyzer()

    print("Sentiment Analysis Demo")
    print("-" * 40)
    print("Enter a sentence to analyze its sentiment.")
    user_text = input("Text: ")

    try:
        result = analyzer.analyze(user_text)
        print_result(result)
    except ValidationError as exc:
        print(f"\n{exc}")
    except Exception as exc:
        print(f"\nUnexpected error: {exc}")

    print("\nValidation Demo")
    print("-" * 40)
    print("Trying an empty input to show validation behavior...")
    try:
        analyzer.analyze("")
    except ValidationError as exc:
        print(exc)


if __name__ == "__main__":
    main()
