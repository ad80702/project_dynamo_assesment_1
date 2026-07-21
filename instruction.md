There's an access log at /app/access.log (Apache combined-log style, one request per line).
Write a summary report as JSON to /app/report.json with exactly these three keys:

1. `total_requests` — an integer count of all log lines (requests) in the file.
2. `unique_ips` — an integer count of distinct client IP addresses that appear in the file.
3. `top_path` — a string with the request path (e.g. "/index.html") that appears most often across all requests. If there's a tie, any of the tied paths is acceptable.

Write valid JSON containing only these three keys to /app/report.json.