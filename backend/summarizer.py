import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class AISummarizer:
    def __init__(self, model_name="gemini-1.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(model_name)
        else:
            self.model = None

    async def summarize(self, text: str) -> str:
        if not self.model or not text or len(text) < 100:
            return None # Don't summarize very short posts
            
        try:
            prompt = f"Summarize this social media post into one concise sentence (max 20 words): {text}"
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Summarization error: {e}")
            return None
