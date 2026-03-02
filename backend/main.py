from fastapi import FastAPI
from typing import List
from .models import Post
from .ranker import RankingEngine
from .fetchers.reddit_fetcher import RedditFetcher
from .fetchers.youtube_fetcher import YouTubeFetcher
from .fetchers.twitter_fetcher import TwitterFetcher
from .fetchers.rss_fetcher import RSSFetcher
from .summarizer import AISummarizer
import os
import asyncio

app = FastAPI(title="Glass Box Social Aggregator")

# Configuration
CHANNELS = {
    "subreddits": ["dataengineering", "machinelearning", "coding"],
    "youtube_channels": ["UC8butISFwT-Wl7EV0hUK0BQ", "UCCezIgC97PvUuR4_gbFUs5g"],
    "twitter_users": ["SpaceX"],
    "rss_feeds": [
        "https://news.ycombinator.com/rss",
        "https://techcrunch.com/feed/"
    ]
}

@app.get("/feed")
async def get_feed(interests: str = "python,data,ai"):
    interest_list = [i.strip() for i in interests.split(",")]
    
    # 1. Initialize Fetchers
    reddit = RedditFetcher()
    youtube = YouTubeFetcher()
    twitter = TwitterFetcher()
    rss = RSSFetcher()
    summarizer = AISummarizer()
    
    all_posts = []
    
    # 2. Fetch all (In a real app, we'd do this in the background/cache)
    all_posts.extend(reddit.fetch_posts(CHANNELS["subreddits"]))
    all_posts.extend(youtube.fetch_posts(CHANNELS["youtube_channels"]))
    all_posts.extend(rss.fetch_posts(CHANNELS["rss_feeds"]))
    all_posts.extend(twitter.get_mock_twitter_posts())
    
    # 3. Rank
    engine = RankingEngine()
    ranked_posts = engine.rank(all_posts, interest_list)
    
    # 4. Summarize Top 5
    top_posts = ranked_posts[:5]
    summary_tasks = [summarizer.summarize(p.content) for p in top_posts]
    summaries = await asyncio.gather(*summary_tasks)
    
    for post, summary in zip(top_posts, summaries):
        if summary:
            post.summary = summary
    
    return ranked_posts

@app.get("/status")
async def status():
    return {"status": "online", "version": "0.1.4"}
