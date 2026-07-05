"""Content Generation Routes"""

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.models.user import User
from app.db.database import get_db
from app.schemas.content import (
    ScriptGenerationRequest,
    ScriptGenerationResponse,
    TitleGenerationRequest,
    TitleGenerationResponse,
    DescriptionGenerationRequest,
    DescriptionGenerationResponse,
    TagGenerationRequest,
    TagGenerationResponse,
)
from app.services.openai_service import OpenAIService

router = APIRouter()


@router.post("/generate-script", response_model=ScriptGenerationResponse)
def generate_script(
    request: ScriptGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate video script using AI"""
    openai_service = OpenAIService()
    
    prompt = f"""Generate a compelling video script for a YouTube video about {request.topic}.
    Duration: {request.duration_minutes} minutes
    Style: {request.style}
    Language: {request.language}
    
    Please provide a well-structured script with:
    - Hook/Introduction
    - Main content points
    - Call to action
    - Outro
    """
    
    script = openai_service.generate_content(prompt)
    word_count = len(script.split())
    estimated_duration = (word_count / 130) * 60  # ~130 words per minute
    
    return ScriptGenerationResponse(
        script=script,
        estimated_duration_seconds=int(estimated_duration),
        word_count=word_count
    )


@router.post("/generate-title", response_model=TitleGenerationResponse)
def generate_title(
    request: TitleGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate video titles using AI"""
    openai_service = OpenAIService()
    
    prompt = f"""Generate {request.count} catchy and SEO-friendly YouTube video titles for a video about {request.topic}.
    Keyword: {request.keyword or 'N/A'}
    
    Requirements:
    - Each title should be under 60 characters
    - Include relevant keywords
    - Make them engaging and clickable
    - Avoid clickbait
    
    Return only the titles, one per line.
    """
    
    response = openai_service.generate_content(prompt)
    titles = [title.strip() for title in response.split('\n') if title.strip()]
    
    return TitleGenerationResponse(titles=titles[:request.count])


@router.post("/generate-description", response_model=DescriptionGenerationResponse)
def generate_description(
    request: DescriptionGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate video description using AI"""
    openai_service = OpenAIService()
    
    prompt = f"""Generate a detailed YouTube video description for a video about {request.topic}.
    Include keywords: {request.include_keywords}
    
    Requirements:
    - Include timestamps if applicable
    - Add relevant keywords naturally
    - Include links to related content
    - Add a compelling call to action
    - Keep it under 5000 characters
    """
    
    description = openai_service.generate_content(prompt)
    
    return DescriptionGenerationResponse(
        description=description,
        character_count=len(description)
    )


@router.post("/generate-tags", response_model=TagGenerationResponse)
def generate_tags(
    request: TagGenerationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate video tags using AI"""
    openai_service = OpenAIService()
    
    prompt = f"""Generate {request.count} relevant tags for a YouTube video about {request.topic}.
    Category: {request.category or 'General'}
    
    Requirements:
    - Tags should be specific and searchable
    - Include long-tail keywords
    - Avoid generic tags
    - Mix popular and niche tags
    
    Return only the tags, separated by commas.
    """
    
    response = openai_service.generate_content(prompt)
    tags = [tag.strip() for tag in response.split(',')]
    
    return TagGenerationResponse(tags=tags[:request.count])
