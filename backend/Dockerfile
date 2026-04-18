FROM python:3.10-slim

WORKDIR /app

# Create non-root user
RUN useradd -m appuser

# Install dependencies first (better cache)
COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy app source
COPY . .

# Set permissions
RUN chown -R appuser:appuser /app

# Switch user
USER appuser

# Flask runs on port 5000
EXPOSE 5000

# Start Flask app
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]