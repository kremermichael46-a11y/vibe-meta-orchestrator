FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default: extended meta-agent demo
CMD ["python", "meta_agent/main_extended.py", "--goal", "Build a minimal invoice generator for German craftsmen"]
