import json
import sys
import requests


API_URL = "http://localhost:5000/predict"
FIXTURE_PATH = "tests/expected_shape.json"


def load_expected_shape():
    with open(FIXTURE_PATH, "r") as file:
        return json.load(file)


def get_prediction():
    payload = {
        "task": "Fix production server outage"
    }

    response = requests.post(API_URL, json=payload, timeout=5)

    if response.status_code != 200:
        print(f"API_ERROR: Expected status 200, got {response.status_code}")
        print(response.text)
        sys.exit(1)

    return response.json()


def resolve_field(response_body, required_field, aliases):
    if required_field in response_body:
        return required_field

    for alias in aliases.get(required_field, []):
        if alias in response_body:
            print(
                f"SCHEMA_DRIFT WARNING: field '{required_field}' not found, "
                f"using '{alias}' instead"
            )
            return alias

    print(
        f"SCHEMA_BREAK ERROR: field '{required_field}' missing "
        f"and no known alias found"
    )
    sys.exit(1)


def run_test():
    expected_shape = load_expected_shape()
    response_body = get_prediction()

    print("Live API response:")
    print(response_body)

    resolved_fields = {}

    for field in expected_shape["required_fields"]:
        resolved_fields[field] = resolve_field(
            response_body,
            field,
            expected_shape["aliases"]
        )

    priority_field = resolved_fields["priority"]
    confidence_field = resolved_fields["confidence"]

    priority = response_body[priority_field]
    confidence = response_body[confidence_field]

    if priority not in expected_shape["priority_values"]:
        print(f"ASSERTION_ERROR: Invalid priority value: {priority}")
        sys.exit(1)

    if not isinstance(confidence, (int, float)):
        print(f"ASSERTION_ERROR: Confidence must be numeric: {confidence}")
        sys.exit(1)

    if confidence < 0 or confidence > 1:
        print(f"ASSERTION_ERROR: Confidence must be between 0 and 1: {confidence}")
        sys.exit(1)

    print("SELF_HEALING_TEST PASSED")


if __name__ == "__main__":
    run_test()