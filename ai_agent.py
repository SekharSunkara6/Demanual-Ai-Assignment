import os
import requests
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

# Gemini LLM Initialization
llm = ChatGoogleGenerativeAI(
    google_api_key=GEMINI_API_KEY,
    model="models/gemini-2.5-pro"
)

def fetch_news_urls(topic: str):
    url = 'https://newsapi.org/v2/everything'
    params = {
        'q': topic,
        'apiKey': NEWSAPI_KEY,
        'language': 'en',
        'sortBy': 'publishedAt',
        'pageSize': 3
    }
    response = requests.get(url, params=params).json()
    urls = []
    if 'articles' in response:
        for article in response['articles']:
            if article.get('url'):
                urls.append(article['url'])
    return urls

def fetch_news_and_generate_post(topic: str):
    # Get clean article URLs from NewsAPI
    top_urls = fetch_news_urls(topic)

    if not top_urls:
        top_urls = ["No recent news URLs found"]

    # Prepare prompt for Gemini
    prompt = (
        f"Here are recent news articles about '{topic}':\n" +
        "\n".join(top_urls) +
        "\n\nGenerate a professional, engaging LinkedIn post summarizing these articles. "
        "Also include an image suggestion starting with 'Image Idea:' on a new line."
    )

    # Generate with Gemini LLM
    response = llm.invoke(prompt)
    linkedin_post = response.content if hasattr(response, "content") else str(response)

    # Parse image idea if present
    image_suggestion = None
    if "Image Idea:" in linkedin_post:
        parts = linkedin_post.split("Image Idea:")
        linkedin_post = parts[0].strip()
        image_suggestion = parts[1].strip()

    return top_urls, linkedin_post, image_suggestion
