from pydantic import BaseModel
from typing import List, Optional


class SimilarityRequest(BaseModel):
    ideator_id: str
    idea_title: str
    idea_summary: str
    idea_theme: str
    category: str


class DifferentiationRequest(BaseModel):
    ideator_id: str
    problem_statement: str
    solution: str
    idea_theme: str
    target_segment: str
    stage1_match_ids: List[str]


class RubricCriterion(BaseModel):
    criterion: str
    description: str
    weight: int


class ScoringRequest(BaseModel):
    submission_id: str
    idea_title: str
    idea_theme: str
    idea_category: str
    idea_summary: str
    problem_statement: str
    solution: str
    target_segment: str
    distribution_channels: Optional[List[str]] = []
    go_to_market_strategy: Optional[str] = ""
    primary_value_drivers: Optional[List[str]] = []
    monetisation_strategy: Optional[str] = ""
    estimated_roi: Optional[str] = ""
    obtainable_market_size: Optional[str] = ""
    estimated_budget: Optional[str] = ""
    time_to_implement: Optional[str] = ""
    implementation_phases: Optional[str] = ""
    expected_risks: Optional[str] = ""
    rubric: List[RubricCriterion]


class IndexIdeaRequest(BaseModel):
    idea_id: str
    idea_title: str
    idea_theme: str
    idea_category: str
    idea_summary: str
    problem_statement: Optional[str] = ""
    solution: Optional[str] = ""
    target_segment: Optional[str] = ""
    go_to_market_strategy: Optional[str] = ""
    revenue_model: Optional[str] = ""
    ideator_name: str
    group: str
    status: str
    pathway: str