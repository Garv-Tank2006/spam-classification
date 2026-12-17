
# 1. Use lightweight Python base image
FROM python:3.12-slim

# 2. Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set working directory
WORKDIR /app

# 4. Copy dependency file
COPY requirements.txt .

# 5. Install dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 6. Copy application code
COPY app/ ./app/

# 7. Copy trained ML model
COPY models/ ./models/

# 8. Create non-root user for security
RUN useradd --create-home appuser && \
    chown -R appuser:appuser /app

USER appuser

# 9. Expose FastAPI port
EXPOSE 8000

# 10. Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
