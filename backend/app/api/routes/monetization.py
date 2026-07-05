"""Monetization Routes"""

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.core.security import get_current_user
from app.models.user import User
from app.models.monetization import Monetization
from app.db.database import get_db

router = APIRouter()


@router.get("/dashboard")
def get_monetization_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get monetization dashboard"""
    if not current_user.is_monetized:
        return {
            "monetized": False,
            "message": "Channel is not monetized yet"
        }
    
    # Get today's earnings
    today = datetime.utcnow().date()
    today_earnings = db.query(Monetization).filter(
        Monetization.user_id == current_user.id,
        Monetization.date >= today
    ).all()
    
    total_revenue = sum(m.revenue for m in today_earnings)
    total_impressions = sum(m.impressions for m in today_earnings)
    
    return {
        "monetized": True,
        "today_earnings": round(total_revenue, 2),
        "today_impressions": total_impressions,
        "monetization_status": current_user.monetization_status
    }


@router.get("/earnings")
def get_earnings(
    days: int = 30,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get earnings data"""
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    earnings = db.query(Monetization).filter(
        Monetization.user_id == current_user.id,
        Monetization.date >= start_date
    ).all()
    
    total_revenue = sum(e.revenue for e in earnings)
    total_impressions = sum(e.impressions for e in earnings)
    
    return {
        "total_revenue": round(total_revenue, 2),
        "total_impressions": total_impressions,
        "average_cpm": round(sum(e.cpm for e in earnings) / len(earnings), 2) if earnings else 0,
        "earnings_breakdown": [{
            "date": e.date.isoformat(),
            "revenue": round(e.revenue, 2),
            "impressions": e.impressions,
            "cpm": round(e.cpm, 2)
        } for e in earnings]
    }


@router.get("/forecast")
def get_earnings_forecast(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get earnings forecast"""
    # Get last 30 days earnings
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=30)
    
    earnings = db.query(Monetization).filter(
        Monetization.user_id == current_user.id,
        Monetization.date >= start_date
    ).all()
    
    if not earnings:
        return {
            "forecast_30_days": 0,
            "forecast_90_days": 0
        }
    
    avg_daily_revenue = sum(e.revenue for e in earnings) / len(earnings)
    forecast_30_days = avg_daily_revenue * 30
    forecast_90_days = avg_daily_revenue * 90
    
    return {
        "forecast_30_days": round(forecast_30_days, 2),
        "forecast_90_days": round(forecast_90_days, 2),
        "based_on_days": len(earnings)
    }


@router.get("/payments")
def get_payments(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get payment history"""
    return {
        "payments": [],
        "total_paid": 0.0
    }
