Your task is to analyze the Apache-style access log located at:

/app/access.log

Complete the following:

1. Count the total number of requests in the log.
2. Count the number of unique client IP addresses.
3. Determine the most frequently requested request path.
4. Write a JSON file to:

   /app/report.json

5. The JSON file must contain exactly these keys:

{
"total_requests": <integer>,
"unique_ips": <integer>,
"top_path": "<string>"
}

The values must accurately reflect the contents of the provided access log.
