# Day 1 (2026-12-23) — Train/Test Split

## The idea in one line

Never judge a model on the same data it studied from — hold back a **test set** it has never seen, and measure performance on that.

## Why it matters

If a model is evaluated on its training data, it can score well simply by **memorising** the answers (overfitting), while failing badly on new, real-world data. The test set simulates "new data" so the score means something.

Think of it like an exam: practice questions (training data) vs. the actual exam paper (test data). Doing well on practice questions you've already seen proves very little.

## How it works

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,    # 25% held back for testing
    random_state=42,   # fixed seed = same split every run (reproducible)
    stratify=y,        # keep class ratios equal in both sets
)
```

- **`test_size`** — fraction held back for testing (0.2–0.3 is common)
- **`random_state`** — makes the shuffle reproducible, so results can be compared fairly
- **`stratify=y`** — important for imbalanced data (e.g. fraud detection): without it, the test set might contain almost no fraud cases by chance

## Rules I follow

1. Fit preprocessing (scaling, imputation) on **training data only** — use a `Pipeline` so this happens automatically and nothing leaks from the test set.
2. Tune choices (threshold, hyperparameters) without peeking at the test set repeatedly, or it stops being an honest measure.
3. Report metrics that fit the problem — for imbalanced data, precision/recall/F1, not accuracy alone.

## Author

**Raja Owais Khan** — final-year BSc Artificial Intelligence, IUST
[LinkedIn](https://www.linkedin.com/in/raja-owais-khan2005)
