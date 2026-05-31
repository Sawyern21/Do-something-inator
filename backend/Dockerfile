# backend/Dockerfile
FROM python:3.13

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
COPY frontend/ ./frontend/

CMD ["python", "app.py"]
