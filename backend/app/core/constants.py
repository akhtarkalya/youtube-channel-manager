"""Application Constants"""

# Video categories for YouTube
VIDEO_CATEGORIES = {
    "1": "Film & Animation",
    "2": "Autos & Vehicles",
    "10": "Music",
    "15": "Pets & Animals",
    "17": "Sports",
    "18": "Short Movies",
    "19": "Travel & Events",
    "20": "Gaming",
    "21": "Videoblogging",
    "22": "People & Blogs",
    "23": "Comedy",
    "24": "Entertainment",
    "25": "News & Politics",
    "26": "Howto & Style",
    "27": "Education",
    "28": "Science & Technology",
    "29": "Nonprofits & Activism",
}

# Video privacy statuses
PRIVACY_STATUSES = ["public", "unlisted", "private"]

# Monetization statuses
MONETIZATION_STATUSES = ["enabled", "disabled", "pending"]

# Default AI prompt templates
AI_PROMPTS = {
    "script": "Generate a compelling video script for a YouTube video about {topic}. The script should be engaging, informative, and around {duration} minutes long.",
    "title": "Generate 5 catchy YouTube video titles for a video about {topic}. The titles should be SEO-friendly and engaging.",
    "description": "Generate a detailed YouTube video description for a video about {topic}. Include relevant keywords and a call to action.",
    "tags": "Generate 20 relevant tags for a YouTube video about {topic}. Tags should be specific and popular search terms.",
}

# Content types
CONTENT_TYPES = ["script", "title", "description", "tags", "thumbnail"]

# Upload statuses
UPLOAD_STATUSES = ["draft", "scheduled", "processing", "published", "failed"]
