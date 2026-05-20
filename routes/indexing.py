from fastapi import APIRouter, HTTPException
from models.requests import IndexIdeaRequest
from models.responses import IndexResponse
from services.openai_service import get_embedding
from services.search_service import index_idea

router = APIRouter()


@router.post("/index-idea", response_model=IndexResponse)
async def index_new_idea(request: IndexIdeaRequest):
    try:
        stage1_text = (
            f"{request.idea_title} "
            f"{request.idea_theme} "
            f"{request.idea_summary}"
        )
        stage2_text = (
            f"{request.problem_statement} "
            f"{request.solution} "
            f"{request.idea_theme} "
            f"{request.target_segment}"
        )

        embedding_stage1 = get_embedding(stage1_text)
        embedding_stage2 = get_embedding(stage2_text)

        document = {
            "idea_id": request.idea_id,
            "idea_title": request.idea_title,
            "idea_theme": request.idea_theme,
            "idea_category": request.idea_category,
            "idea_summary": request.idea_summary,
            "problem_statement": request.problem_statement,
            "solution": request.solution,
            "target_segment": request.target_segment,
            "go_to_market_strategy": request.go_to_market_strategy,
            "revenue_model": request.revenue_model,
            "ideator_name": request.ideator_name,
            "group": request.group,
            "status": request.status,
            "pathway": request.pathway,
            "embedding_stage1": embedding_stage1,
            "embedding_stage2": embedding_stage2
        }

        success = index_idea(document)

        if success:
            return IndexResponse(
                idea_id=request.idea_id,
                status="success",
                message="Idea indexed successfully"
            )
        else:
            raise HTTPException(
                status_code=500,
                detail="Failed to index idea"
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))