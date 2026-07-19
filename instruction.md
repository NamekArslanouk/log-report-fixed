There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` (integer) — the number of non-empty lines in the log.
2. `unique_ips` (integer) — the count of distinct client IPs (first
   whitespace-delimited field of each line).
3. `top_path` (string) — the request path (e.g. `/index.html`) that appears
   most often across all requests. Ties may be broken arbitrarily.

Save the result to `/app/report.json` when you are done.