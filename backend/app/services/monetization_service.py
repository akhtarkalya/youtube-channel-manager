"""Monetization Service"""

from typing import Dict, Any


class MonetizationService:
    """Service for monetization operations"""

    @staticmethod
    def calculate_cpm(revenue: float, impressions: int) -> float:
        """Calculate CPM (Cost Per Mille)"""
        if impressions == 0:
            return 0
        return (revenue / impressions) * 1000

    @staticmethod
    def calculate_rpm(revenue: float, views: int) -> float:
        """Calculate RPM (Revenue Per Mille)"""
        if views == 0:
            return 0
        return (revenue / views) * 1000

    @staticmethod
    def calculate_ctr(clicks: int, impressions: int) -> float:
        """Calculate CTR (Click-Through Rate)"""
        if impressions == 0:
            return 0
        return (clicks / impressions) * 100
