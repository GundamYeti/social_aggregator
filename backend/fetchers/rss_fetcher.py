import feedparser
from datetime import datetime
from ..models import Post
import time

class RSSFetcher:
    def __init__(self):
        pass

    def fetch_posts(self, rss_urls: list, limit: int = 10):
        posts = []
        for url in rss_urls:
            try:
                feed = feedparser.parse(url)
                for entry in feed.entries[:limit]:
                    # Extract timestamp
                    dt = datetime.now()
                    if hasattr(entry, 'published_parsed'):
                        dt = datetime.fromtimestamp(time.mktime(entry.published_parsed))
                    
                    # Engagement score (RSS doesn't have likes, so we use 0 or a proxy)
                    engagement = 0.0
                    
                    posts.append(Post(
                        id=f"rss_{entry.link}",
                        source="rss",
                        author=feed.feed.get('title', 'Unknown Blog'),
                        title=entry.get('title', 'No Title'),
                        content=entry.get('summary', entry.get('description', '')),
                        url=entry.link,
                        timestamp=dt,
                        engagement_score=engagement
                    ))
            except Exception as e:
                print(f"Error fetching RSS {url}: {e}")
        return posts
