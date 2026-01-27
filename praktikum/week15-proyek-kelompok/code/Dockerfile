# Dockerfile
FROM python:3.14-alpine

WORKDIR /app

# Copy source code
COPY cpu_scheduler.py .
COPY data/ ./data/

# Make script executable
RUN chmod +x cpu_scheduler.py

# Run the application
CMD ["python", "cpu_scheduler.py"]