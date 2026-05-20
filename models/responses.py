from pydantic import BaseModel
from typing import List, Optional


class IdeaMatch(BaseModel):
    idea_id: str
    title: str
    ideator_name: str
    group: str
    uniqueness_percentage: float
    similarity_percentage: float


class SimilarityResponse(BaseModel):
    uniqueness_score: float
    similarity_case: str
    decision_options: List[str]
    matches: List[IdeaMatch]


class Differentiator(BaseModel):
    idea_id: str
    title: str
    ideator_name: str
    group: str
    uniqueness_percentage: float
    key_overlaps: List[str]
    key_differentiators: List[str]


class DifferentiationResponse(BaseModel):
    results: List[Differentiator]


class ScoreItem(BaseModel):
    criterion: str
    weight: int
    score: float
    rationale: str


class ScoringResponse(BaseModel):
    submission_id: str
    scores: List[ScoreItem]
    total_score: float
    ai_score_percentage: float
    draft_feedback: str


class IndexResponse(BaseModel):
    idea_id: str
    status: str
    message: str