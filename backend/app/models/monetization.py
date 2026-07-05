"""Monetization Model"""

from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from datetime import datetime
from app.db.database import Base


class Monetization(Base):
    """Monetization model"""

    __tablename__ = "monetization"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    video_id = Column(Integer, ForeignKey("videos.id"))
    
    # Earnings
    revenue = Column(Float, default=0.0)  # In USD
    cpm = Column(Float, default=0.0)  # Cost Per Mille (1000 views)
    rpm = Column(Float, default=0.0)  # Revenue Per Mille
    
    # Impressions and clicks
    impressions = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    ctr = Column(Float, default=0.0)  # Click-through rate
    
    # Monetization type
    monetization_type = Column(String(50))  # adsense, memberships, super_chat, etc
    
    # Status
    status = Column(String(50), default="pending")  # pending, approved, rejected
    
    # Timestamps
    date = Column(DateTime, default=datetime.utcnow, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Monetization user_id={self.user_id}>"
