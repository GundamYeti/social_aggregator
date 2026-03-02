# 🪟 Glass Box Social Aggregator

A cross-platform (Windows, macOS, Android) social media aggregator that puts the user in control of the recommendation algorithm. No infinite scroll, no black-box manipulation—just the content you want, when you want it.

---

## 🎯 The Philosophy: "Glass Box"
Most social media algorithms are "Black Boxes"—proprietary, addictive, and opaque. This project uses a **Glass Box** approach:
- **Transparent Ranking:** Every post in your feed shows a "Score Breakdown" explaining exactly why it was prioritized.
- **Batching:** Designed to be checked 3–4 times a day to prevent doom-scrolling.
- **Hidden Gem Prioritization:** Explicit logic to find high-quality content from trusted sources that hasn't gone viral yet.

---

## 🏗️ System Architecture

### 1. Backend: Python (FastAPI)
The engine that handles data fetching and ranking.
- **Fetchers:** Modular scripts for Reddit, YouTube, and Twitter (v1.0).
- **Ranking Engine:** A customizable logic layer that scores posts based on user-defined weights (Interest Match, Recency, Hidden Gem potential).
- **Storage:** Currently stateless (real-time fetch), moving toward a local SQLite cache for historical tracking.

### 2. Frontend: Flutter
A single codebase serving Windows, macOS, and the Galaxy S24+ (Android).
- **Clean Feed:** A minimalist list of batched posts.
- **Algo-Sliders:** Real-time adjustment of ranking weights.

---

## 🚀 Roadmap

### Phase 1: Data & Engine (Current)
- [x] Scaffolding Backend & Models.
- [x] **Reddit Integration:** Fetching 'New' posts from target subreddits.
- [x] **YouTube Integration:** Tracking specific channel uploads via Data API v3.
- [ ] **Twitter/X Integration:** Tracking a select list of high-signal users.

### Phase 2: The Flutter App
- [ ] Scaffold Flutter project for Desktop/Mobile.
- [ ] Connect UI to FastAPI backend.
- [ ] Implement "Algorithm Control" panel.

### Phase 3: Advanced Features
- [ ] RSS Feed Support.
- [ ] LLM-based Summarization (using Gemini).
- [ ] Local Caching for offline reading.

---

## 🛠️ Setup & Usage

### 1. Configure Environment
Create a `.env` file in the root directory:
```env
REDDIT_CLIENT_ID=your_id
REDDIT_CLIENT_SECRET=your_secret
REDDIT_USER_AGENT=python:social_aggregator:v0.1
YOUTUBE_API_KEY=your_google_key
```

### 2. Run the Backend
```powershell
pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --reload
```
Visit `http://localhost:8000/feed` to see your ranked data.

---
*Empowering users to own their attention.*
