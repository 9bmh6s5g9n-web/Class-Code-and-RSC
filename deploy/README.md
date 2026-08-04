# LLaMA-3 13B FastAPI inference deployment

This folder contains a minimal deployment to serve a LLaMA-3 13B model as an HTTP inference endpoint suitable for calling from an iPhone Shortcut or any HTTP client.

IMPORTANT: LLaMA-3 weights are provided by Meta under license. You must accept Meta's license and place the model weights in the `model/` directory (see `convert_weights.sh` and README for instructions). This repository does NOT include model weights.

Files included:
- Dockerfile: GPU-ready image using PyTorch and bitsandbytes
- docker-compose.yml: quick compose to run the service
- requirements.txt: Python deps
- fastapi_server.py: FastAPI app exposing POST /generate
- convert_weights.sh: helper script to download/prepare weights (placeholders; requires HF login and accepted license)
- llm_forecasting_adapter.py: small adapter to call the local endpoint from the forecasting repo
- README.md: instructions to get running and iPhone Shortcut example
- iphone_shortcut.md: instructions + sample curl (Shortcuts export omitted for safety)

Security note: do not expose the endpoint publicly without auth. Use a reverse proxy, API key, or cloud provider auth.
