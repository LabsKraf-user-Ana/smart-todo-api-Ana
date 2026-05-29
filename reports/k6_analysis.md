# K6 Performance Analysis

## Ramp-up Test Analysis

The ramp-up test gradually increased traffic up to 50 virtual users. The API remained stable during the test, with successful responses and no major degradation. The response time stayed below the required threshold of 800ms for p95 latency, and the failure rate remained below 2%. This shows that the Flask prediction API can handle normal traffic growth under local testing conditions.

## Spike Test Analysis

The spike test simulated a sudden traffic burst from a low number of users to 100 virtual users. The API handled the spike successfully. The p95 response time was 16.24ms, the p95 waiting time was 14.86ms, and the request failure rate was 0.00%. All checks passed successfully, including status 200, priority field validation, and confidence field validation. This shows that the server recovered cleanly and did not crash during the sudden load increase.