from fastapi import FastAPI
from app.database import Base, engine
from app.routes import lead, content

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI SaaS Engine (KeaBuilder Style)")

app.include_router(lead.router, prefix="/lead", tags=["Lead"])
app.include_router(content.router, prefix="/content", tags=["Content"])

@app.get("/")
def root():
    return {"status": "running"}