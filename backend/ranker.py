from typing import List
from .models import Post

class RankingEngine:
    def __init__(self, weights: dict = None):
        # Default weights
        self.weights = weights or {
            "interest_match": 1.0,   # Keyword matching
            "hidden_gem": 0.5,      # Lower engagement = potential hidden gem
            "recency": 0.8,         # How new it is
            "author_loyalty": 0.3    # Posts from your specifically watched users
        }

    def score_post(self, post: Post, user_interests: List[str]) -> Post:
        score = 0.0
        boosts = []

        # 1. Recency Score (Example: decay over 24 hours)
        # (Simplified for now)
        score += self.weights["recency"]
        
        # 2. Interest Match (Simple keyword matching)
        match_count = sum(1 for word in user_interests if word.lower() in post.title.lower())
        if match_count > 0:
            boost = match_count * self.weights["interest_match"]
            score += boost
            boosts.append(f"Matched {match_count} interests (+{boost:.1f})")

        # 3. Hidden Gem Logic (Inversely proportional to engagement)
        # If engagement is low but it's from a trusted source/topic, boost it.
        if post.engagement_score < 100:
            boost = self.weights["hidden_gem"]
            score += boost
            boosts.append(f"Hidden Gem potential (+{boost:.1f})")

        post.raw_score = round(score, 2)
        post.boost_reasons = boosts
        return post

    def rank(self, posts: List[Post], user_interests: List[str]) -> List[Post]:
        scored_posts = [self.score_post(p, user_interests) for p in posts]
        # Sort by score descending
        return sorted(scored_posts, key=lambda x: x.raw_score, reverse=True)
