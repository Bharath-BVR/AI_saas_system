from pydantic import BaseModel

class LeadInput(BaseModel):
    name: str
    email: str
    message: str


class ProductInput(BaseModel):
    product_name: str
    audience: str