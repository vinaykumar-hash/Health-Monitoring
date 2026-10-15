# =============================================================================
# Stage 1: Build Next.js Frontend Static Export
# =============================================================================
FROM node:20-alpine AS frontend-builder
WORKDIR /app/frontend

COPY frontend/package*.json ./
RUN npm install

COPY frontend/ ./
RUN npm run build

# =============================================================================
# Stage 2: Python Backend Runtime
# =============================================================================
FROM python:3.11-slim AS backend

# Install system dependencies (Tesseract OCR for reports, libpq for Postgres)
RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr \
    libpq-dev \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies with CPU-optimized PyTorch
COPY backend/requirements.txt ./backend/
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu && \
    pip install --no-cache-dir -r ./backend/requirements.txt

# Copy backend application source
COPY backend/ ./backend/

# Copy the compiled static frontend from Stage 1 into frontend/out
COPY --from=frontend-builder /app/frontend/out ./frontend/out

# Ensure uploads directory exists
RUN mkdir -p /app/backend/uploads

WORKDIR /app/backend

EXPOSE 8000

# Auto-migrate database tables, seed default patient if needed, and run FastAPI
CMD ["sh", "-c", "python -c 'from app.database import engine, Base; from app.models import user, patient, doctor, report, analysis; Base.metadata.create_all(bind=engine)' && python create_dummy_patient.py && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
