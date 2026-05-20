import json
from fastapi import APIRouter, HTTPException
from models.requests import ScoringRequest
from models.responses import ScoringResponse, ScoreItem
from services.openai_service import call_gpt4o

router = APIRouter()


@router.post("/pre-score", response_model=ScoringResponse)
async def pre_score(request: ScoringRequest):
    try:
        rubric_text = "\n".join([
            f"- {c.criterion} "
            f"(max score: {c.weight}): {c.description}"
            for c in request.rubric
        ])

        prompt = f"""You are an expert innovation evaluator \
for Access Bank iD8 platform.

Score this idea submission against each rubric criterion.

RUBRIC:
{rubric_text}

SUBMISSION:
Title: {request.idea_title}
Theme: {request.idea_theme}
Category: {request.idea_category}
Problem: {request.problem_statement}
Solution: {request.solution}
Target Segment: {request.target_segment}
Go To Market: {request.go_to_market_strategy}
Distribution Channels: {', '.join(request.distribution_channels)}
Value Drivers: {', '.join(request.primary_value_drivers)}
Monetisation: {request.monetisation_strategy}
Market Size: {request.obtainable_market_size}
Estimated ROI: {request.estimated_roi}
Budget: {request.estimated_budget}
Timeline: {request.time_to_implement}
Risks: {request.expected_risks}

INSTRUCTIONS:
- Score each criterion from 0 to its maximum weight
- Write ONE clear sentence of rationale per criterion
- The sentence must explain why you gave that score
- Calculate total_score as the sum of all scores
- Calculate ai_score_percentage as (total_score / 100) * 100
- Return JSON only, no text outside the JSON

Return this exact format:
{{
  "scores": [
    {{
      "criterion": "Problem Clarity",
      "weight": 10,
      "score": 8,
      "rationale": "The submission clearly explains the \
problem and why it matters."
    }}
  ],
  "total_score": 78,
  "ai_score_percentage": 78.0,
  "draft_feedback": "2 to 3 sentence overall feedback paragraph"
}}"""

        gpt_response = call_gpt4o(prompt)
        parsed = json.loads(gpt_response)

        scores = [ScoreItem(**s) for s in parsed["scores"]]

        return ScoringResponse(
            submission_id=request.submission_id,
            scores=scores,
            total_score=parsed["total_score"],
            ai_score_percentage=parsed["ai_score_percentage"],
            draft_feedback=parsed["draft_feedback"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))