from fastapi import APIRouter, HTTPException
from models.requests import SimilarityRequest
from models.responses import SimilarityResponse, IdeaMatch
from services.openai_service import get_embedding
from services.search_service import search_similar_ideas

router = APIRouter()


def get_decision(uniqueness_score: float):
    if uniqueness_score >= 80:
        return {
            "similarity_case": "slightly_similar",
            "decision_options": ["proceed"]
        }
    elif uniqueness_score >= 60:
        return {
            "similarity_case": "fairly_similar",
            "decision_options": [
                "refine",
                "collaborate",
                "check_differentiation"
            ]
        }
    else:
        return {
            "similarity_case": "highly_similar",
            "decision_options": [
                "collaborate",
                "submit_new_idea"
            ]
        }


@router.post("/similarity-check", response_model=SimilarityResponse)
async def similarity_check(request: SimilarityRequest):
    try:
        combined_text = (
            f"{request.idea_title} "
            f"{request.idea_theme} "
            f"{request.idea_summary} "
            f"{request.category}"
        )

        embedding = get_embedding(combined_text)
        raw_results = search_similar_ideas(embedding)

        matches = []
        for result in raw_results:
            score = result["@search.score"]
            
            # --- PERFECTLY CALIBRATED AZURE VECTOR SCALING BOUNDS ---
            # Calibrated around your real data's raw vector limits.
            # 0.580 maps an unrelated concept to 100% Uniqueness.
            # 0.950 maps a duplicate concept to 0% Uniqueness.
            MIN_BOUND = 0.580
            MAX_BOUND = 0.950
            
            # Enforce strict boundary safety constraints
            clamped_score = max(MIN_BOUND, min(score, MAX_BOUND))
            
            # Linear normalization mapping formula
            normalized_similarity = (clamped_score - MIN_BOUND) / (MAX_BOUND - MIN_BOUND)
            
            similarity_pct = round(normalized_similarity * 100, 1)
            uniqueness_pct = round((1.0 - normalized_similarity) * 100, 1)

            matches.append(IdeaMatch(
                idea_id=result["idea_id"],
                title=result["idea_title"],
                ideator_name=result["ideator_name"],
                group=result["group"],
                uniqueness_percentage=uniqueness_pct,
                similarity_percentage=similarity_pct
            ))

        matches.sort(
            key=lambda x: x.similarity_percentage,
            reverse=True
        )

        overall_uniqueness = (
            matches[0].uniqueness_percentage
            if matches else 100.0
        )
        decision = get_decision(overall_uniqueness)

        return SimilarityResponse(
            uniqueness_score=overall_uniqueness,
            similarity_case=decision["similarity_case"],
            decision_options=decision["decision_options"],
            matches=matches
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
