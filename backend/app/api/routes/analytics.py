"""Analytics Routes"""

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.core.security import get_current_user
from app.models.user import User
from app.models.analytics import ChannelAnalytics, VideoAnalytics
from app.db.database import get_db

router = APIRouter()


@router.get("/dashboard")
def get_dashboard(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get analytics dashboard data"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    # Get channel analytics
    analytics = db.query(ChannelAnalytics).filter(
        ChannelAnalytics.user_id == current_user.id,
        ChannelAnalytics.date >= start_date
    ).all()
    
    if not analytics:
        return {
            "total_views": 0,
            "total_subscribers": 0,
            "total_videos": 0,
            "watch_hours": 0,
            "trend": []
        }
    
    latest = analytics[-1]
    
    return {
        "total_views": latest.total_views,
        "total_subscribers": latest.total_subscribers,
        "total_videos": latest.total_videos,
        "watch_hours": latest.total_watch_hours,
        "analytics": [{
            "date": a.date.isoformat(),
            "views": a.total_views,
            "subscribers": a.total_subscribers,
            "watch_hours": a.total_watch_hours
        } for a in analytics]
    }


@router.get("/performance")
def get_performance(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get performance metrics"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    # Get video analytics
    videos = db.query(VideoAnalytics).filter(
        VideoAnalytics.user_id == current_user.id,
        VideoAnalytics.date >= start_date
    ).all()
    
    if not videos:
        return {
            "top_videos": [],
            "average_metrics": {}
        }
    
    # Calculate averages
    total_videos = len(videos)
    avg_views = sum(v.views for v in videos) / total_videos if total_videos > 0 else 0
    avg_retention = sum(v.retention_rate for v in videos) / total_videos if total_videos > 0 else 0
    
    return {
        "average_metrics": {
            "views": int(avg_views),
            "retention_rate": round(avg_retention, 2),
            "total_videos": total_videos
        },
        "videos": [{
            "id": v.video_id,
            "views": v.views,
            "watch_hours": round(v.watch_hours, 2),
            "retention_rate": round(v.retention_rate, 2)
        } for v in videos]
    }


@router.get("/audience")
def get_audience(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get audience insights"""
    # This would typically integrate with YouTube Analytics API
    return {
        "demographics": {
            "age_groups": {},
            "countries": {},
            "gender": {}
        },
        "top_referrers": [],
        "device_breakdown": {}
    }


@router.get("/traffic")
def get_traffic(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get traffic sources"""
    # This would typically integrate with YouTube Analytics API
    return {
        "sources": {
            "youtube_browse": 0,
            "youtube_search": 0,
            "external": 0,
            "direct": 0
        },
        "top_traffic_sources": []
    }
