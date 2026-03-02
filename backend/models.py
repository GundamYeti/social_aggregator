from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Post(BaseModel):
    id: str
    source: str  # 'reddit', 'youtube', 'twitter'
    author: str
    title: str
    content: str
    url: str
    timestamp: datetime
    engagement_score: float # Likes/Upvotes/Comments
    
    # AI Analysis
    summary: Optional[str] = None
    
    # Algorithm details (filled by the ranker)
    raw_score: float = 0.0
    boost_reasons: List[str] = []
