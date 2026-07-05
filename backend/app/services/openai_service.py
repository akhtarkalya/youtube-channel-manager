"""OpenAI Integration Service"""

from typing import Optional
from openai import OpenAI
from app.core.config import settings


class OpenAIService:
    """Service for OpenAI API interactions"""

    def __init__(self):
        """Initialize OpenAI service"""
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        self.max_tokens = settings.OPENAI_MAX_TOKENS

    def generate_content(self, prompt: str, max_tokens: Optional[int] = None) -> str:
        """Generate content using GPT"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful YouTube content creator assistant.",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=max_tokens or self.max_tokens,
                temperature=0.7,
            )

            return response.choices[0].message.content
        except Exception as e:
            print(f"Error generating content: {e}")
            return ""

    def generate_script(self, topic: str, duration: int = 10) -> str:
        """Generate video script"""
        prompt = f"""
        Generate a {duration} minute video script for YouTube about: {topic}
        
        The script should include:
        - Hook (first 10 seconds)
        - Introduction
        - Main content (3-5 key points)
        - Call to action
        - Outro
        
        Make it engaging and conversational.
        """
        return self.generate_content(prompt)

    def generate_title(self, topic: str) -> list:
        """Generate video titles"""
        prompt = f"""
        Generate 5 catchy and SEO-friendly YouTube video titles for a video about: {topic}
        
        Requirements:
        - Under 60 characters
        - Include relevant keywords
        - Engaging and clickable
        
        Return only titles, one per line.
        """
        response = self.generate_content(prompt)
        return [title.strip() for title in response.split('\n') if title.strip()]

    def generate_description(self, topic: str) -> str:
        """Generate video description"""
        prompt = f"""
        Generate a detailed YouTube video description for a video about: {topic}
        
        Include:
        - Brief summary
        - Timestamps (if applicable)
        - Relevant links
        - Call to action
        """
        return self.generate_content(prompt)

    def generate_tags(self, topic: str, count: int = 20) -> list:
        """Generate video tags"""
        prompt = f"""
        Generate {count} relevant tags for a YouTube video about: {topic}
        
        Include long-tail keywords and specific terms.
        Return only tags separated by commas.
        """
        response = self.generate_content(prompt)
        return [tag.strip() for tag in response.split(',')]
