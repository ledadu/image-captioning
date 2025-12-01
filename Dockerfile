FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY batch_caption.py .

# Create batches directory
RUN mkdir -p /app/batches

# Set environment variable for Python to run unbuffered
ENV PYTHONUNBUFFERED=1

CMD ["python", "batch_caption.py"]
