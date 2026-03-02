import os
import praw
from datetime import datetime
from ..models import Post
from dotenv import load_dotenv

load_dotenv()

class RedditFetcher:
    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT")
        )

    def fetch_posts(self, subreddits: list, limit: int = 25):
        posts = []
        for sub_name in subreddits:
            try:
                subreddit = self.reddit.subreddit(sub_name)
                # We fetch 'new' to find hidden gems, or 'hot' for curated
                for submission in subreddit.new(limit=limit):
                    posts.append(Post(
                        id=f"reddit_{submission.id}",
                        source="reddit",
                        author=f"u/{submission.author}",
                        title=submission.title,
                        content=submission.selftext[:500] + "..." if len(submission.selftext) > 500 else submission.selftext,
                        url=f"https://reddit.com{submission.permalink}",
                        timestamp=datetime.fromtimestamp(submission.created_utc),
                        engagement_score=float(submission.score)
                    ))
            except Exception as e:
                print(f"Error fetching r/{sub_name}: {e}")
        return posts
