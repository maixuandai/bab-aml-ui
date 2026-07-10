FROM python:3.12-slim

WORKDIR /app

# Cài deps trước để tận dụng layer cache.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source. secrets.toml / .env bị loại qua .dockerignore -> không bake creds.
COPY . .

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:8501/_stcore/health').status==200 else 1)"

ENTRYPOINT ["streamlit", "run", "streamlit_app.py", \
  "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
