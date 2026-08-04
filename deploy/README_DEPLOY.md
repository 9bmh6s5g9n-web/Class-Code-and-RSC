LLaMA-3 13B (cloud) deployment

Quick start (assumes you have accepted Meta/Hugging Face license for LLaMA-3 13B and have a Hugging Face token):

1) Place model weights
   - Ensure you have download access to the repo (meta-llama/Llama-3-13b-chat-hf).
   - Set HF_TOKEN env var on the host or place the model files into deploy/model/ (use `huggingface-cli` or `snapshot_download`).

2) Build & run (GPU host with Docker + NVIDIA runtime)
   - docker compose build
   - export HF_TOKEN="<your_token>"
   - docker compose up -d

3) Test locally
   curl -X POST "http://localhost:8000/generate" -H "Content-Type: application/json" -d '{"prompt":"Q: What is the probability (in percent) that EVENT occurs within 6 months? Answer with a single percent and one-sentence rationale.", "max_new_tokens":120 }'

4) iPhone Shortcut example
   - Create a new shortcut that does a POST to https://<your-host>/generate with the JSON body above and shows the returned text.

Notes & caveats
- LLaMA-3 weights require a license from Meta; do not share weights publicly.
- This container uses bitsandbytes 4-bit loading to reduce VRAM. For multiple concurrent users you will need a multi-GPU host or managed inference.
- Secure the endpoint with a reverse proxy and auth before exposing to the public internet.
