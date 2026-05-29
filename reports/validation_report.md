# Validation Report

## Accuracy

The model achieved an accuracy of **0.81** on the test set.

## Confusion Matrix

Labels order: High, Medium, Low

```text
[[10  5  0]
 [ 0 12  3]
 [ 0  0 12]]
```

## Classification Report

```text
              precision    recall  f1-score   support

        High       1.00      0.67      0.80        15
         Low       0.80      1.00      0.89        12
      Medium       0.71      0.80      0.75        15

    accuracy                           0.81        42
   macro avg       0.84      0.82      0.81        42
weighted avg       0.84      0.81      0.81        42

```

## Insight

The model performs well for a simple baseline. Some confusion may happen between Medium and Low priority tasks because both can contain general planning or reading-related language.
