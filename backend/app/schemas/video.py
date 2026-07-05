"""Video Schemas"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class VideoBase(BaseModel):
    """Base video schema"""
    title: str
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    privacy_status: str = "private"


class VideoCreate(VideoBase):
    """Video creation schema"""
    pass


class VideoUpdate(BaseModel):
    """Video update schema"""
    title: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    privacy_status: Optional[str] = None


class VideoResponse(VideoBase):
    """Video response schema"""
    id: int
    youtube_video_id: Optional[str] = None
    status: str
    duration_seconds: Optional[int] = None
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
