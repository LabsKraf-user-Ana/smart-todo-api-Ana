````md
# Smart To-Do AI Predictor

An end-to-end AI Testing capstone project that combines Machine Learning, Flask APIs, Performance Testing with K6, and Self-Healing Automated Tests.

---

# Project Overview

This project predicts the priority of a task description using a machine learning model trained on labeled task data.

Example request:

```json
{
  "task": "Fix production server outage"
}
```

Example response:

```json
{
  "priority": "High",
  "confidence": 0.91
}
```

The project demonstrates the complete workflow of:

- Training an ML model
- Exposing it through a Flask API
- Load testing the API with K6
- Creating self-healing tests that survive API schema changes

---

# Features

- Machine Learning text classifier
- Flask REST API
- Simple web UI
- K6 ramp-up load testing
- K6 spike testing
- Self-healing automated tests
- API schema drift detection

---

# Project Structure

```text
smart-todo-api/
│
├── data/
│   └── tasks.csv
│
├── model/
│   └── priority_model.pkl
│
├── reports/
│   ├── validation_report.md
│   ├── k6_analysis.md
│   └── healing_explanation.md
│
├── templates/
│   └── index.html
│
├── tests/
│   ├── ramp_up_test.js
│   ├── spike_test.js
│   ├── self_healing_test.py
│   └── expected_shape.json
│
├── app.py
├── train.py
├── requirements.txt
└── README.md
```

---

# Dataset

The dataset contains 200 manually labeled tasks categorized into:

- High
- Medium
- Low

---

# Machine Learning 

The ML pipeline uses:

- TfidfVectorizer
- Multinomial Naive Bayes

Steps:

1. Load dataset
2. Split train/test data
3. Vectorize text
4. Train classifier
5. Evaluate accuracy
6. Save trained model in priority_model.pkl file


---

# Web UI

The project includes a simple browser-based UI built with HTML, CSS, and JavaScript.

Features:

- Task input field
- Predict button
- Priority display
- Confidence score display

---

# Performance Testing with K6

## Ramp-Up Test

Purpose:

- Identify degradation point
- Measure response time
- Validate API stability

---

## Spike Test

Purpose:

- Simulate sudden traffic spikes
- Test recovery behavior
- Detect failures under load

---



# Self-Healing Test

The project includes a self-healing test mechanism that survives API schema changes.

Example:

Original response:

```json
{
  "priority": "High"
}
```

Changed response:

```json
{
  "level": "High"
}
```

The self-healing test:

1. Detects missing fields
2. Searches known aliases
3. Logs schema drift warnings
4. Continues testing automatically



Example warning:

```text
SCHEMA_DRIFT WARNING: field 'priority' not found, using 'level' instead
```

---

# Demo Workflow video
[Watch Demo video] (https://labskraft27-my.sharepoint.com/:v:/g/personal/els2_labskraft_com/IQCSL_lGjA_JS7ecX2UFUTdxAZoVlYECKYCT9XHT8pd_dSY?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=nnLuP0)

The demo includes:

1. Training the ML model
2. Running the Flask API
3. Using the web UI
4. Running K6 performance tests
5. Demonstrating self-healing behavior

````
