# 1. Use the official lightweight Python base image
FROM python:3.11-slim

# 2. Set working directory
WORKDIR /app

# 3. Copy dependency file first for Docker layer caching
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --upgrade pip \
    && pip install -r requirements.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 5. Copy project
COPY . .

# 6. Copy the selected MLflow model
COPY src/serving/model /app/src/serving/model

# 7. Copy model artifacts to paths expected by serving code
COPY src/serving/model/3b1a41221fc44548aed629fa42b762e0/artifacts/model /app/model
COPY src/serving/model/3b1a41221fc44548aed629fa42b762e0/artifacts/feature_columns.txt /app/feature_columns.txt
COPY src/serving/model/3b1a41221fc44548aed629fa42b762e0/artifacts/preprocessing.pkl /app/model/preprocessing.pkl

# 8. Python configuration
ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

# 9. FastAPI port
EXPOSE 8000

# 10. Start FastAPI
CMD ["python", "-m", "uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]