FROM pytorch/pytorch:2.2.0-cuda11.8-cudnn8-runtime

WORKDIR /app

# Install system deps
RUN apt-get update && apt-get install -y git curl build-essential && rm -rf /var/lib/apt/lists/*

# Copy requirements and server
COPY requirements.txt /app/requirements.txt
RUN pip --no-cache-dir install -r /app/requirements.txt

COPY fastapi_server.py /app/fastapi_server.py
COPY llm_forecasting_adapter.py /app/llm_forecasting_adapter.py
COPY convert_weights.sh /app/convert_weights.sh
RUN chmod +x /app/convert_weights.sh

ENV MODEL_NAME="/app/model"
ENV HF_TOKEN=""

EXPOSE 8000

CMD ["bash", "-lc", "uvicorn fastapi_server:app --host 0.0.0.0 --port 8000 --workers 1"]
