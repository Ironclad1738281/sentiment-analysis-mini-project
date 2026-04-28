# Sample Results

The following sample output matches the expected console behavior from running:

```bash
python test_sentiment.py
```

```text
Sentiment Analysis Evaluation
==============================================================================================================
+----------------------------------------------+------------+-------------+------------+-----------+
| Sentence                                     | Expected   | Predicted   |   Polarity | Result    |
+==============================================+============+=============+============+===========+
| I absolutely loved the product and would     | Positive   | Positive    |       0.7  | Correct   |
| recommend it to everyone.                    |            |             |            |           |
+----------------------------------------------+------------+-------------+------------+-----------+
| The customer service was helpful and         | Positive   | Positive    |       0.38 | Correct   |
| friendly.                                    |            |             |            |           |
+----------------------------------------------+------------+-------------+------------+-----------+
| This experience exceeded my expectations.    | Positive   | Neutral     |       0    | Uncertain |
+----------------------------------------------+------------+-------------+------------+-----------+
| The app is easy to use and works very well.  | Positive   | Positive    |       0.32 | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+
| I am very disappointed with the quality of   | Negative   | Negative    |      -0.98 | Correct   |
| this item.                                   |            |             |            |           |
+----------------------------------------------+------------+-------------+------------+-----------+
| The service was slow and the staff was rude. | Negative   | Negative    |      -0.3  | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+
| This product broke after one day of use.     | Negative   | Neutral     |       0    | Uncertain |
+----------------------------------------------+------------+-------------+------------+-----------+
| The experience was frustrating and           | Negative   | Negative    |      -0.52 | Correct   |
| unpleasant.                                  |            |             |            |           |
+----------------------------------------------+------------+-------------+------------+-----------+
| The package arrived on Tuesday.              | Neutral    | Neutral     |       0    | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+
| The meeting is scheduled for 3 PM.           | Neutral    | Neutral     |       0    | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+
| This phone has a six-inch screen.            | Neutral    | Neutral     |       0    | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+
| The document contains five sections.         | Neutral    | Neutral     |       0    | Correct   |
+----------------------------------------------+------------+-------------+------------+-----------+

Summary
----------------------------------------
Total sentences : 12
Correct          : 10
Accuracy         : 83.33%
```

## Notes

- The two `Uncertain` outcomes are useful discussion points in an interview because they highlight rule-based limitations.
- Exact polarity values can vary slightly across environments, but the structure and overall accuracy should remain very similar.
