# Sentiment Analysis Mini Project

A polished, interview-ready Python mini project that uses **TextBlob** to classify text as **Positive**, **Negative**, or **Neutral**. The project focuses on practical NLP usage, clean code structure, input validation, and a small evaluation set that is easy to explain during a recruiter or hiring manager walkthrough.

## Overview

This project demonstrates a lightweight sentiment analysis workflow using a reusable `SentimentAnalyzer` class. It includes:

- input validation for empty and non-string inputs
- single-text and batch sentiment analysis
- a terminal demo for live recording
- a 12-sentence evaluation script with accuracy reporting
- a documented sample output file for GitHub presentation

## Features

- Reusable `SentimentAnalyzer` class with docstrings and type hints
- TextBlob-based sentiment scoring using polarity and subjectivity
- Clear validation errors for invalid input
- Batch analysis support
- Recruiter-friendly console output using `tabulate`
- Simple evaluation summary with discussion of uncertain predictions

## Tech Stack

- Python 3.10+
- [TextBlob](https://textblob.readthedocs.io/en/dev/)
- [tabulate](https://pypi.org/project/tabulate/)

## Project Structure

```text
sentiment-analysis-mini-project/
├── README.md
├── requirements.txt
├── sentiment_analyzer.py
├── run_demo.py
├── test_sentiment.py
├── results/
│   └── sample_results.md
└── .gitignore
```

## Setup Instructions

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Optional TextBlob Note

This project uses TextBlob's built-in sentiment functionality, so no additional corpus download is required for the included demo and evaluation scripts.

## How To Run

Run the interactive demo:

```bash
python run_demo.py
```

Run the evaluation script:

```bash
python test_sentiment.py
```

## Example Output

Interactive demo example:

```text
Sentiment Analysis Demo
----------------------------------------
Enter a sentence to analyze its sentiment.
Text: I really enjoyed using this tool.

Analysis Result
----------------------------------------
Input        : I really enjoyed using this tool.
Sentiment    : Positive
Polarity     : 0.5
Subjectivity : 0.4

Validation Demo
----------------------------------------
Trying an empty input to show validation behavior...
Validation error: input text cannot be empty.
```

For the full evaluation sample output, see [results/sample_results.md](/Users/chandunallamothu/Downloads/sentiment-analysis-mini-project/results/sample_results.md).

## Validation Behavior

- Empty input returns: `Validation error: input text cannot be empty.`
- Non-string input returns: `Validation error: input must be a string.`

Example:

```python
from sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
analyzer.analyze("")      # raises ValidationError
analyzer.analyze(123)     # raises ValidationError
```

## Basic Evaluation Summary

The evaluation set includes 12 sentences:

- 4 positive
- 4 negative
- 4 neutral

Using the rule-based thresholds below:

- polarity `> 0.1` -> `Positive`
- polarity `< -0.1` -> `Negative`
- otherwise -> `Neutral`

On the included sample run, the project achieves **83.33% accuracy (10/12 correct)**.

## Analysis Of 2 Incorrect Or Uncertain Predictions

### 1. "This experience exceeded my expectations."

Expected sentiment: `Positive`  
Observed prediction: `Neutral`

Why this can happen:

- The sentence expresses positive meaning, but it does so in a subtle way.
- TextBlob relies on lexical polarity and may not strongly score phrases like "exceeded my expectations" without more contextual understanding.

### 2. "This product broke after one day of use."

Expected sentiment: `Negative`  
Observed prediction: `Neutral`

Why this can happen:

- The sentence is clearly negative to a human reader, but it is phrased as a factual statement rather than emotionally charged language.
- Rule-based polarity can miss failure-related context when the wording is descriptive instead of opinion-heavy.

## Demo Video Script

Use this outline for a 1-2 minute recording:

1. Introduce the project
   - "This is a Python mini project for sentiment analysis using TextBlob."
   - "It classifies text as Positive, Negative, or Neutral and includes validation and simple evaluation."
2. Show the files
   - Briefly open `sentiment_analyzer.py`, `run_demo.py`, and `test_sentiment.py`.
   - Mention the reusable class, input validation, and evaluation script.
3. Run the demo
   - Execute `python run_demo.py`.
   - Enter a positive or negative sentence.
   - Point out sentiment, polarity, and subjectivity.
   - Show the built-in empty-input validation example.
4. Run the tests
   - Execute `python test_sentiment.py`.
   - Show the table with expected vs. predicted sentiment and the final accuracy.
5. Explain results and limitations
   - Mention that simple NLP tools are fast and easy to implement.
   - Explain that some subtle or factual sentences may be misclassified.
   - Note that a transformer model would likely improve accuracy on nuanced inputs.

## Future Improvements

- Replace TextBlob with a Hugging Face transformer model for stronger contextual understanding
- Add a FastAPI endpoint for API-based usage
- Evaluate on a larger and more diverse dataset
- Improve neutral classification with better thresholds or calibration
