"""API Dependencies"""

from fastapi import Depends, HTTPException, status
from app.core.security import get_current_user
from app.models.user import User


async def get_admin_user(current_user: User = Depends(get_current_user)) -> User:
    """Get admin user"""
    # This would check if user has admin role
    return current_user
