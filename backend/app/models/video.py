"""Video Model"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON
from datetime import datetime
from app.db.database import Base


class Video(Base):
    """Video model"""

    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Video info
    youtube_video_id = Column(String(255), unique=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    
    # Metadata
    tags = Column(JSON)  # List of tags
    category = Column(String(100))
    language = Column(String(10), default="en")
    
    # File info
    video_file_path = Column(String(255))
    thumbnail_file_path = Column(String(255))
    duration_seconds = Column(Integer)  # Duration in seconds
    file_size_bytes = Column(Integer)
    
    # Status
    status = Column(String(50), default="draft")  # draft, scheduled, processing, published, failed
    upload_status = Column(String(50))
    error_message = Column(Text)
    
    # Publishing
    publish_at = Column(DateTime)  # Scheduled publish time
    published_at = Column(DateTime)  # Actual publish time
    privacy_status = Column(String(50), default="private")  # public, unlisted, private
    
    # AI Generated
    ai_script = Column(Text)
    ai_generated = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Video {self.title}>"
