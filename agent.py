import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI()  # Make sure OPENAI_API_KEY is set in your environment

class NewsAgent:
    def __init__(self):
        pass

    def fetch_article(self, url: str) -> str:
        """Fetch news article text from a given URL"""
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            # Extract paragraph text
            paragraphs = soup.find_all("p")
            article = " ".join([p.get_text() for p in paragraphs])
            return article.strip()
        except Exception as e:
            return f"Error fetching article: {e}"

    def summarize(self, text: str) -> str:
        """Summarize text using LLM"""
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a news summarizer."},
                    {"role": "user", "content": f"Summarize this news article:\n\n{text}"}
                ],
                max_tokens=200
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error summarizing: {e}"
