import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [
    { duration: "10s", target: 5 },
    { duration: "5s", target: 100 },
    { duration: "30s", target: 100 },
    { duration: "10s", target: 5 },
    { duration: "30s", target: 5 },
  ],
  thresholds: {
    http_req_duration: ["p(95)<800"],
    http_req_failed: ["rate<0.02"],
    http_req_waiting: ["p(95)<600"],
  },
};

const tasks = [
  "Fix production server outage",
  "Resolve payment gateway failure",
  "Submit tax documents before deadline",
  "Prepare monthly team report",
  "Schedule department meeting",
  "Review pull requests",
  "Book team lunch",
  "Update project documentation",
  "Read industry newsletter",
  "Watch training video",
  "Fix login authentication bug",
  "Handle urgent client complaint",
  "Prepare quarterly report",
  "Resolve API timeout errors",
  "Organize training materials",
];

export default function () {
  const randomTask = tasks[Math.floor(Math.random() * tasks.length)];

  const payload = JSON.stringify({
    task: randomTask,
  });

  const params = {
    headers: {
      "Content-Type": "application/json",
    },
  };

  const res = http.post(
    "http://localhost:5000/predict",
    payload,
    params
  );

  check(res, {
    "status is 200": (r) => r.status === 200,
    "priority exists": (r) => r.json().priority !== undefined,
    "confidence exists": (r) => r.json().confidence !== undefined,
  });

  sleep(1);
}