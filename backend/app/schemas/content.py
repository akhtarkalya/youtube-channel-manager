"""Content Generation Schemas"""

from pydantic import BaseModel
from typing import Optional, List


class ScriptGenerationRequest(BaseModel):
    """Script generation request"""
    topic: str
    duration_minutes: int = 10
    style: Optional[str] = "educational"
    language: str = "en"


class ScriptGenerationResponse(BaseModel):
    """Script generation response"""
    script: str
    estimated_duration_seconds: int
    word_count: int


class TitleGenerationRequest(BaseModel):
    """Title generation request"""
    topic: str
    keyword: Optional[str] = None
    count: int = 5


class TitleGenerationResponse(BaseModel):
    """Title generation response"""
    titles: List[str]


class DescriptionGenerationRequest(BaseModel):
    """Description generation request"""
    topic: str
    include_keywords: Optional[bool] = True


class DescriptionGenerationResponse(BaseModel):
    """Description generation response"""
    description: str
    character_count: int


class TagGenerationRequest(BaseModel):
    """Tag generation request"""
    topic: str
    count: int = 20
    category: Optional[str] = None


class TagGenerationResponse(BaseModel):
    """Tag generation response"""
    tags: List[str]
