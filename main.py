from fastapi import FastAPI
from routes import (
    similarity,
    differentiation,
    scoring,
    indexing,
    description
)

app = FastAPI(
    title="Access iD8 AI Services",
    description=(
        "AI endpoints for similarity check, "
        "differentiation analysis, pre-scoring, "
        "idea indexing and description generation"
    ),
    version="1.0.0"
)

app.include_router(
    similarity.router,
    prefix="/api/ai",
    tags=["Similarity Check"]
)
app.include_router(
    differentiation.router,
    prefix="/api/ai",
    tags=["Differentiation Check"]
)
app.include_router(
    scoring.router,
    prefix="/api/ai",
    tags=["AI Scoring"]
)
app.include_router(
    indexing.router,
    prefix="/api/ai",
    tags=["Idea Indexing"]
)
app.include_router(
    description.router,
    prefix="/api/ai",
    tags=["Description Generation"]
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "running",
        "service": "Access iD8 AI Services",
        "version": "1.0.0",
        "endpoints": [
            "POST /api/ai/similarity-check",
            "POST /api/ai/differentiation-check",
            "POST /api/ai/pre-score",
            "POST /api/ai/index-idea",
            "POST /api/ai/generate-description"
        ]
    }