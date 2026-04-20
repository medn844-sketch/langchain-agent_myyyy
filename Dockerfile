FROM python:3.10-slim

WORKDIR /app

COPY backend/requirements.txt backend/requirements.txt
COPY frontend/requirements.txt frontend/requirements.txt

RUN pip install --no-cache-dir -r backend/requirements.txt \
    && pip install --no-cache-dir -r frontend/requirements.txt

COPY backend/ backend/
COPY frontend/ frontend/

EXPOSE 8000
EXPOSE 7860

CMD ["sh", "-c", "cd backend && python server.py & cd frontend && python app.py"]
