import os
from googleapiclient.discovery import build
from datetime import datetime, timedelta
from ..models import Post
from dotenv import load_dotenv

load_dotenv()

class YouTubeFetcher:
    def __init__(self):
        self.api_key = os.getenv("YOUTUBE_API_KEY")
        if self.api_key:
            self.youtube = build("youtube", "v3", developerKey=self.api_key)
        else:
            self.youtube = None

    def fetch_posts(self, channel_ids: list, limit: int = 5):
        if not self.youtube:
            print("YouTube API key missing.")
            return []

        posts = []
        for channel_id in channel_ids:
            try:
                # Fetch recent videos from channel
                request = self.youtube.search().list(
                    part="snippet",
                    channelId=channel_id,
                    maxResults=limit,
                    order="date",
                    type="video"
                )
                response = request.execute()

                for item in response.get("items", []):
                    snippet = item["snippet"]
                    video_id = item["id"]["videoId"]
                    
                    # Fetch statistics for engagement score
                    stats_request = self.youtube.videos().list(
                        part="statistics",
                        id=video_id
                    )
                    stats_response = stats_request.execute()
                    view_count = 0
                    if stats_response["items"]:
                        view_count = int(stats_response["items"][0]["statistics"].get("viewCount", 0))

                    posts.append(Post(
                        id=f"youtube_{video_id}",
                        source="youtube",
                        author=snippet["channelTitle"],
                        title=snippet["title"],
                        content=snippet["description"][:500],
                        url=f"https://www.youtube.com/watch?v={video_id}",
                        timestamp=datetime.strptime(snippet["publishedAt"], "%Y-%m-%dT%H:%M:%SZ"),
                        engagement_score=float(view_count)
                    ))
            except Exception as e:
                print(f"Error fetching YouTube channel {channel_id}: {e}")
        return posts
