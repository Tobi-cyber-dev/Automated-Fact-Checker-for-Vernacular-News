from pydantic import BaseModel

class NewsRequest(BaseModel):
    text: str
    language: str = "auto"