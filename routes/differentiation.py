import json
from fastapi import APIRouter, HTTPException
from models.requests import DifferentiationRequest
from models.responses import DifferentiationResponse, Differentiator
from services.openai_service import get_embedding, call_gpt4o
from services.search_service import search_within_pool

router = APIRouter()


@router.post(
    "/differentiation-check",
    response_model=DifferentiationResponse
)
async def differentiation_check(request: DifferentiationRequest):
    try:
        combined_text = (
            f"{request.problem_statement} "
            f"{request.solution} "
            f"{request.idea_theme} "
            f"{request.target_segment}"
        )

        embedding = get_embedding(combined_text)
        raw_results = search_within_pool(
            embedding,
            request.stage1_match_ids
        )

        results = []
        for result in raw_results:
            score = result["@search.score"]
            uniqueness_pct = round((1 - score) * 100, 1)

            prompt = f"""You are an expert innovation analyst \
for Access Bank iD8.

Compare these two ideas and return a JSON object with:
- key_overlaps: list of exactly 2 shared aspects
- key_differentiators: list of exactly 2 distinct differences

New idea:
Problem: {request.problem_statement}
Solution: {request.solution}
Theme: {request.idea_theme}
Target segment: {request.target_segment}

Existing idea:
Problem: {result.get('problem_statement', '')}
Solution: {result.get('solution', '')}
Theme: {result.get('idea_theme', '')}
Target segment: {result.get('target_segment', '')}

Return only valid JSON in this exact format:
{{
  "key_overlaps": ["overlap 1", "overlap 2"],
  "key_differentiators": ["differentiator 1", "differentiator 2"]
}}"""

            gpt_response = call_gpt4o(prompt)
            parsed = json.loads(gpt_response)

            results.append(Differentiator(
                idea_id=result["idea_id"],
                title=result["idea_title"],
                ideator_name=result["ideator_name"],
                group=result["group"],
                uniqueness_percentage=uniqueness_pct,
                key_overlaps=parsed["key_overlaps"],
                key_differentiators=parsed["key_differentiators"]
            ))

        return DifferentiationResponse(results=results)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))