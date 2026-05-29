# Self-Healing Test Explanation

The self-healing test script validates the API response structure before executing assertions. The script compares the live API response against the expected response shape stored in expected_shape.json.

If a required field is missing, the script checks a list of known aliases. For example, if the API changes the field name from "priority" to "level", the script automatically detects the change, logs a SCHEMA_DRIFT warning, and continues the test using the alias field.

If no known alias is found, the script logs a SCHEMA_BREAK error and stops execution. This approach makes automated tests more resilient to small API schema changes.