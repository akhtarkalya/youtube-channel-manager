"""YouTube Integration Routes"""

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.models.user import User
from app.db.database import get_db
from app.services.youtube_service import YouTubeService

router = APIRouter()


@router.get("/channel")
def get_channel_info(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get YouTube channel information"""
    if not current_user.youtube_channel_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="YouTube channel not connected"
        )
    
    youtube_service = YouTubeService(current_user)
    channel_info = youtube_service.get_channel_info()
    
    return channel_info


@router.get("/videos")
def get_videos(
    max_results: int = 10,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's YouTube videos"""
    if not current_user.youtube_channel_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="YouTube channel not connected"
        )
    
    youtube_service = YouTubeService(current_user)
    videos = youtube_service.get_videos(max_results=max_results)
    
    return {"videos": videos}


@router.post("/auth-url")
def get_auth_url():
    """Get YouTube OAuth URL"""
    youtube_service = YouTubeService(None)
    auth_url = youtube_service.get_auth_url()
    
    return {"auth_url": auth_url}


@router.post("/auth-callback")
def handle_auth_callback(
    code: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Handle YouTube OAuth callback"""
    youtube_service = YouTubeService(current_user)
    token_info = youtube_service.get_token_from_code(code)
    
    if token_info:
        current_user.youtube_access_token = token_info.get('access_token')
        current_user.youtube_refresh_token = token_info.get('refresh_token')
        db.commit()
        
        return {"message": "YouTube account connected successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Failed to authenticate with YouTube"
    )


@router.get("/analytics")
def get_channel_analytics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get YouTube channel analytics"""
    if not current_user.youtube_channel_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="YouTube channel not connected"
        )
    
    youtube_service = YouTubeService(current_user)
    analytics = youtube_service.get_analytics()
    
    return analytics
