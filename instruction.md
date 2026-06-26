Parse the Apache-style access log at /app/access.log and write a JSON report to /app/report.json.



Success criteria:

1\. /app/report.json exists and contains valid JSON.

2\. total\_requests is an integer equal to the number of log lines.

3\. unique\_ips is an integer equal to the number of distinct client IP addresses.

4\. top\_page is a string containing the most frequently requested URL path.

