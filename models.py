from pydantic import BaseModel
from typing import List, Optional

class PostRequest(BaseModel):
    topic: str

class PostResponse(BaseModel):
    topic: str
    news_sources: List[str]
    linkedin_post: str
    image_suggestion: Optional[str]
