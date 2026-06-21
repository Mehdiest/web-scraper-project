# Base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Prevent .pyc files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY Requirements.txt .

RUN pip install --no-cache-dir -r Requirements.txt

# Copy project files
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Run API server
CMD ["uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "8000"]