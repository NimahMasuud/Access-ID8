import json
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.openai_service import call_gpt4o

router = APIRouter()


class DescriptionRequest(BaseModel):
    question_title: str
    template_context: str = "Innovation idea submission form"


class DescriptionResponse(BaseModel):
    question_title: str
    suggested_description: str


@router.post(
    "/generate-description",
    response_model=DescriptionResponse
)
async def generate_description(request: DescriptionRequest):
    try:
        prompt = f"""You are an expert in innovation management \
for Access Bank iD8 platform.

An Admin is creating a submission template and has added \
a question with this title:

Question Title: {request.question_title}
Template Context: {request.template_context}

Generate a clear helpful description for this question \
that guides ideators when filling in the form.

The description must:
- Be one to two sentences maximum
- Be clear and specific about what information is needed
- Use simple language any bank employee understands
- Be relevant to innovation submissions at Access Bank

Return only valid JSON in this exact format:
{{
  "suggested_description": "your description here"
}}"""

        gpt_response = call_gpt4o(prompt)
        parsed = json.loads(gpt_response)

        return DescriptionResponse(
            question_title=request.question_title,
            suggested_description=parsed["suggested_description"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))