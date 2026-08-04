iPhone / Shortcuts example

If you want to call the endpoint from your iPhone, use a Shortcuts action configured as follows:
- Method: POST
- URL: https://<your-host>/generate
- Headers: Content-Type: application/json
- Request Body (JSON): {"prompt":"Q: What is the probability (in percent) that EVENT occurs within 6 months? Answer with a single percent and a one-sentence rationale.", "max_new_tokens":120}

Parse the JSON response and display the `text` field.

Curl example you can run from any terminal:

curl -X POST "http://localhost:8000/generate" -H "Content-Type: application/json" -d '{"prompt":"Q: What is the probability (in percent) that EVENT occurs within 6 months? Answer with a single percent and one-sentence rationale.", "max_new_tokens":120 }'
