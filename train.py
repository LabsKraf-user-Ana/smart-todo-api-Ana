import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


DATA_PATH = "data/tasks.csv"
MODEL_PATH = "model/priority_model.pkl"
REPORT_PATH = "reports/validation_report.md"


def main():
    # 1. Load dataset
    df = pd.read_csv(DATA_PATH)

    # 2. Basic validation
    required_columns = {"task_description", "priority"}
    if not required_columns.issubset(df.columns):
        raise ValueError("CSV must contain task_description and priority columns")

    df = df.dropna()

    X = df["task_description"]
    y = df["priority"]

    # 3. Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # 4. Build model pipeline
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])

    # 5. Train model
    model.fit(X_train, y_train)

    # 6. Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    matrix = confusion_matrix(y_test, y_pred, labels=["High", "Medium", "Low"])
    report = classification_report(y_test, y_pred)

    print("Model training completed")
    print(f"Accuracy: {accuracy:.2f}")
    print("\nConfusion Matrix:")
    print(matrix)
    print("\nClassification Report:")
    print(report)

    # 7. Save model
    os.makedirs("model", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\nModel saved to: {MODEL_PATH}")

    # 8. Save validation report
    os.makedirs("reports", exist_ok=True)

    with open(REPORT_PATH, "w") as f:
        f.write("# Validation Report\n\n")
        f.write(f"## Accuracy\n\n")
        f.write(f"The model achieved an accuracy of **{accuracy:.2f}** on the test set.\n\n")

        f.write("## Confusion Matrix\n\n")
        f.write("Labels order: High, Medium, Low\n\n")
        f.write("```text\n")
        f.write(str(matrix))
        f.write("\n```\n\n")

        f.write("## Classification Report\n\n")
        f.write("```text\n")
        f.write(report)
        f.write("\n```\n\n")

        f.write("## Insight\n\n")
        f.write(
            "The model performs well for a simple baseline. "
            "Some confusion may happen between Medium and Low priority tasks because both can contain general planning or reading-related language.\n"
        )

    print(f"Validation report saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()