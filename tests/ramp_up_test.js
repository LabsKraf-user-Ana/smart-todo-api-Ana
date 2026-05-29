import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [
    { duration: "60s", target: 10 },
    { duration: "120s", target: 50 },
    { duration: "30s", target: 50 },
    { duration: "30s", target: 0 },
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
  "Clean desktop folders",
  "Update LinkedIn profile",
  "Fix login authentication bug",
  "Prepare quarterly report",
  "Organize training materials",
  "Review vendor proposals",
  "Resolve API timeout errors",
  "Browse productivity blogs",
  "Update internal wiki pages",
  "Handle urgent client complaint",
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

  const res = http.post("http://localhost:5000/predict", payload, params);

  check(res, {
    "status is 200": (r) => r.status === 200,
    "response has priority": (r) => {
      const body = r.json();
      return body.priority !== undefined;
    },
    "response has confidence": (r) => {
      const body = r.json();
      return body.confidence !== undefined;
    },
  });

  sleep(1);
}