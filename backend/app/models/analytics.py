"""Analytics Model"""

from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from datetime import datetime
from app.db.database import Base


class ChannelAnalytics(Base):
    """Channel analytics model"""

    __tablename__ = "channel_analytics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Channel stats
    total_views = Column(Integer, default=0)
    total_subscribers = Column(Integer, default=0)
    total_videos = Column(Integer, default=0)
    total_watch_hours = Column(Float, default=0.0)  # In hours
    
    # Engagement
    total_likes = Column(Integer, default=0)
    total_comments = Column(Integer, default=0)
    total_shares = Column(Integer, default=0)
    
    # Growth
    subscribers_gained = Column(Integer, default=0)
    views_gained = Column(Integer, default=0)
    
    # Timestamps
    date = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<ChannelAnalytics user_id={self.user_id}>"


class VideoAnalytics(Base):
    """Video analytics model"""

    __tablename__ = "video_analytics"

    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Video stats
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    watch_hours = Column(Float, default=0.0)
    average_watch_duration = Column(Float, default=0.0)  # In seconds
    
    # Engagement
    click_through_rate = Column(Float, default=0.0)
    retention_rate = Column(Float, default=0.0)
    
    # Timestamps
    date = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<VideoAnalytics video_id={self.video_id}>"
