"""Analytics Service"""

from typing import Dict, Any


class AnalyticsService:
    """Service for analytics operations"""

    @staticmethod
    def calculate_growth(current: int, previous: int) -> float:
        """Calculate growth percentage"""
        if previous == 0:
            return 0
        return ((current - previous) / previous) * 100

    @staticmethod
    def get_trending_videos(videos: list) -> list:
        """Get trending videos"""
        return sorted(videos, key=lambda x: x.get('views', 0), reverse=True)[:10]

    @staticmethod
    def get_audience_metrics(analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Get audience metrics"""
        return {
            "total_subscribers": analytics_data.get('subscribers', 0),
            "total_views": analytics_data.get('views', 0),
            "watch_hours": analytics_data.get('watch_hours', 0),
        }
