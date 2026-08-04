from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from typing import Optional

app = FastAPI()

class GenRequest(BaseModel):
    prompt: str
    max_new_tokens: Optional[int] = 256

# Load model lazily on first request to keep container start fast
MODEL = None
TOKENIZER = None

def load_model():
    global MODEL, TOKENIZER
    if MODEL is not None:
        return
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    model_name = os.environ.get('MODEL_NAME', '/app/model')
    hf_token = os.environ.get('HF_TOKEN', None)
    # If model_name is a HF repo id, set use_auth_token
    use_auth = hf_token if hf_token else None
    print(f"Loading model from {model_name}...")
    TOKENIZER = AutoTokenizer.from_pretrained(model_name, use_fast=False)
    MODEL = AutoModelForCausalLM.from_pretrained(
        model_name,
        device_map='auto',
        load_in_4bit=True,
        trust_remote_code=True,
        use_auth_token=use_auth
    )
    print("Model loaded.")

@app.post('/generate')
async def generate(req: GenRequest):
    try:
        load_model()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model load error: {e}")
    import torch
    input_ids = TOKENIZER(req.prompt, return_tensors='pt').input_ids.to(next(MODEL.parameters()).device)
    with torch.no_grad():
        out = MODEL.generate(input_ids, max_new_tokens=req.max_new_tokens, do_sample=False)
    text = TOKENIZER.decode(out[0], skip_special_tokens=True)
    return {"text": text}
