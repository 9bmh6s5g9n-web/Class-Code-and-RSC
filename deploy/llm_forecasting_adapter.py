# Adapter to call local inference endpoint from llm_forecasting or other code
import requests
import os

API_URL = os.environ.get('INFERENCE_URL', 'http://localhost:8000/generate')
HF_API_KEY = os.environ.get('HF_API_KEY', '')

def call_local(prompt, max_new_tokens=256):
    payload = {"prompt": prompt, "max_new_tokens": max_new_tokens}
    r = requests.post(API_URL, json=payload, timeout=120)
    r.raise_for_status()
    return r.json().get('text','')

if __name__ == '__main__':
    import sys
    prompt = ' '.join(sys.argv[1:]) or 'Hello world'
    print(call_local(prompt))
