"""Reusable sentiment analysis utility built with TextBlob."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from textblob import TextBlob


class ValidationError(ValueError):
    """Raised when input validation fails."""


@dataclass(frozen=True)
class SentimentResult:
    """Structured sentiment analysis result."""

    input: str
    sentiment: str
    polarity: float
    subjectivity: float

    def to_dict(self) -> dict[str, Any]:
        """Convert the result into a serializable dictionary."""
        return {
            "input": self.input,
            "sentiment": self.sentiment,
            "polarity": self.polarity,
            "subjectivity": self.subjectivity,
        }


class SentimentAnalyzer:
    """Analyze sentiment using TextBlob polarity thresholds."""

    POSITIVE_THRESHOLD = 0.1
    NEGATIVE_THRESHOLD = -0.1

    def validate_input(self, text: Any) -> None:
        """Validate that the input is a non-empty string.

        Args:
            text: Value to validate.

        Raises:
            ValidationError: If the input is not a string or is empty.
        """
        if not isinstance(text, str):
            raise ValidationError("Validation error: input must be a string.")

        if not text.strip():
            raise ValidationError("Validation error: input text cannot be empty.")

    def analyze(self, text: Any) -> dict[str, Any]:
        """Analyze the sentiment of a single text input.

        Args:
            text: The input text to analyze.

        Returns:
            A dictionary containing the input text, sentiment label,
            polarity, and subjectivity.

        Raises:
            ValidationError: If the input is invalid.
            RuntimeError: If TextBlob processing fails unexpectedly.
        """
        self.validate_input(text)

        try:
            blob = TextBlob(text)
            polarity = float(blob.sentiment.polarity)
            subjectivity = float(blob.sentiment.subjectivity)
            sentiment = self._label_from_polarity(polarity)
            result = SentimentResult(
                input=text,
                sentiment=sentiment,
                polarity=round(polarity, 2),
                subjectivity=round(subjectivity, 2),
            )
            return result.to_dict()
        except ValidationError:
            raise
        except Exception as exc:
            raise RuntimeError(f"Sentiment analysis failed: {exc}") from exc

    def analyze_batch(self, sentences: list[str]) -> list[dict[str, Any]]:
        """Analyze a batch of sentences.

        Args:
            sentences: A list of text inputs.

        Returns:
            A list of analysis results.

        Raises:
            ValidationError: If the outer container is not a list or any item is invalid.
        """
        if not isinstance(sentences, list):
            raise ValidationError("Validation error: sentences must be provided as a list.")

        return [self.analyze(sentence) for sentence in sentences]

    def _label_from_polarity(self, polarity: float) -> str:
        """Map TextBlob polarity to a sentiment label."""
        if polarity > self.POSITIVE_THRESHOLD:
            return "Positive"
        if polarity < self.NEGATIVE_THRESHOLD:
            return "Negative"
        return "Neutral"
