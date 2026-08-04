#!/usr/bin/env bash
set -e

# convert_weights.sh
# Placeholder helper script to prepare model weights for inference.
# You MUST obtain the LLaMA-3 13B weights from Meta/Hugging Face and place them in ./model or set MODEL_DIR.

MODEL_REPO="meta-llama/Llama-3-13b-chat-hf" # replace if different
MODEL_DIR="./model"

if [ -z "$HF_TOKEN" ]; then
  echo "ERROR: Please export HF_TOKEN environment variable with your Hugging Face token that has access to the model."
  exit 1
fi

mkdir -p "$MODEL_DIR"

echo "Downloading model from Hugging Face (this requires license access)..."
# This uses the huggingface-cli to download. You must have `huggingface_hub` tools available.
python - <<PY
from huggingface_hub import snapshot_download
import os
repo = os.environ.get('HF_MODEL_REPO','