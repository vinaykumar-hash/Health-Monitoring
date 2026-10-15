import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="HealthAgent API",
    description="Agentic AI healthcare decision-support system API",
    version="0.1.0"
)

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "HealthAgent API"}

from app.api import auth, reports, patients, reviews
app.include_router(auth.router)
app.include_router(reports.router)
app.include_router(patients.router)
app.include_router(reviews.router)

# Mount frontend static export (Next.js out/ directory)
FRONTEND_OUT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "out")
)

if os.path.exists(FRONTEND_OUT):
    app.mount("/", StaticFiles(directory=FRONTEND_OUT, html=True), name="frontend")
