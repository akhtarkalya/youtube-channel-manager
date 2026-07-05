"""YouTube Integration Service"""

import os
from typing import Optional, Dict, Any
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from app.core.config import settings


class YouTubeService:
    """Service for YouTube API interactions"""

    def __init__(self, user=None):
        """Initialize YouTube service"""
        self.user = user
        self.scopes = [
            "https://www.googleapis.com/auth/youtube.force-ssl",
            "https://www.googleapis.com/auth/youtube",
            "https://www.googleapis.com/auth/youtube.readonly",
            "https://www.googleapis.com/auth/youtube.upload",
        ]

    def get_auth_url(self) -> str:
        """Get YouTube OAuth URL"""
        # This would typically use OAuth2 flow
        return "https://accounts.google.com/o/oauth2/auth"

    def get_token_from_code(self, code: str) -> Optional[Dict[str, Any]]:
        """Get token from authorization code"""
        # This would exchange auth code for tokens
        return {"access_token": "", "refresh_token": ""}

    def get_channel_info(self) -> Dict[str, Any]:
        """Get channel information"""
        if not self.user or not self.user.youtube_access_token:
            return {}

        try:
            credentials = Credentials(token=self.user.youtube_access_token)
            youtube = build("youtube", "v3", credentials=credentials)

            request = youtube.channels().list(
                part="snippet,statistics,contentDetails",
                mine=True
            )
            response = request.execute()

            if response["items"]:
                channel = response["items"][0]
                return {
                    "id": channel["id"],
                    "name": channel["snippet"]["title"],
                    "description": channel["snippet"]["description"],
                    "subscribers": channel["statistics"].get("subscriberCount", 0),
                    "views": channel["statistics"].get("viewCount", 0),
                    "videos": channel["statistics"].get("videoCount", 0),
                }
        except Exception as e:
            print(f"Error getting channel info: {e}")
            return {}

    def get_videos(self, max_results: int = 10) -> list:
        """Get user's videos"""
        if not self.user or not self.user.youtube_access_token:
            return []

        try:
            credentials = Credentials(token=self.user.youtube_access_token)
            youtube = build("youtube", "v3", credentials=credentials)

            # Get uploads playlist
            channel_request = youtube.channels().list(
                part="contentDetails", mine=True
            )
            channel_response = channel_request.execute()

            if not channel_response["items"]:
                return []

            uploads_playlist_id = channel_response["items"][0]["contentDetails"][
                "relatedPlaylists"
            ]["uploads"]

            # Get videos from playlist
            videos_request = youtube.playlistItems().list(
                part="snippet",
                playlistId=uploads_playlist_id,
                maxResults=max_results,
            )
            videos_response = videos_request.execute()

            videos = []
            for item in videos_response.get("items", []):
                videos.append({
                    "id": item["snippet"]["resourceId"]["videoId"],
                    "title": item["snippet"]["title"],
                    "description": item["snippet"]["description"],
                    "thumbnail": item["snippet"]["thumbnails"]["default"]["url"],
                    "published_at": item["snippet"]["publishedAt"],
                })

            return videos
        except Exception as e:
            print(f"Error getting videos: {e}")
            return []

    def get_analytics(self) -> Dict[str, Any]:
        """Get channel analytics"""
        return {
            "views": 0,
            "watch_time": 0,
            "subscribers": 0,
        }
