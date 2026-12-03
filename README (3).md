# Q3 — Python API Interaction

This program sends an HTTP GET request to the public JSONPlaceholder test API:

`https://jsonplaceholder.typicode.com/posts/1`

It parses the JSON response and saves it as `response.json` in this folder.

## Run the program

From the repository root:
```bash
python API/api_client.py
```
On Linux/macOS:
```bash
python3 API/api_client.py
```

The program uses `urllib` and `json` from Python's standard library, so no external package installation is needed. Internet access is required.

## API concepts demonstrated
- HTTP GET request
- API endpoint
- HTTP response status
- JSON parsing
- Saving structured data to a file
- Basic network error handling

**Evidence:** Run the program yourself and add a screenshot to `../Screenshots/api-run.png`. The generated `response.json` is the actual response from your run.
