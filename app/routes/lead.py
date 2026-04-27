from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import LeadInput
from app.database import SessionLocal
from app.models import Lead
from app.services.scoring import score_lead
from app.services.ai_service import generate_response
from app.services.memory_service import store_memory, get_context

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/process")
#for asyncronous support
#async def process_lead(write remaining line of code)
def process_lead(data: LeadInput, db: Session = Depends(get_db)):
    score = score_lead(data.message, data.email)
    context = get_context()

    prompt = f"""
    You are an AI assistant for a SaaS funnel builder.

    Previous context:
    {context}

    Lead:
    Name: {data.name}
    Message: {data.message}
    Score: {score}

    Rules:
    - Hot → persuasive
    - Warm → informative
    - Cold → nurturing

    Generate a short reply.
    """

    reply = generate_response(prompt)

    #for asyncronous support
    #import asyncio
    #reply = await asyncio.to_thread(generate_response, prompt)

    db_lead = Lead(
        name=data.name,
        email=data.email,
        message=data.message,
        score=score
    )
    db.add(db_lead)
    db.commit()

    store_memory(data.message)

    return {
        "score": score,
        "reply": reply
    }