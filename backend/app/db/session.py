"""Database session management"""

from app.db.database import SessionLocal


def get_session():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
