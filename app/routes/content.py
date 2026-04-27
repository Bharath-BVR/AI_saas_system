from fastapi import APIRouter
from app.schemas import ProductInput
from app.services.ai_service import generate_response

router = APIRouter()

@router.post("/generate")
def generate_content(data: ProductInput):
    prompt = f"""
    Create high-converting funnel content.

    Product: {data.product_name}
    Audience: {data.audience}

    Output:
    - Headline
    - Description
    - CTA

    Keep it concise and persuasive.
    """

    content = generate_response(prompt)

    return {"content": content}