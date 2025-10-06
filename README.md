# Demanual AI LinkedIn Post Generator

Welcome to **Demanual AI**, an AI-powered API service that dynamically fetches the latest news on a keyword topic and generates professional, engaging LinkedIn-style posts using Google Gemini API and LangChain.

## Features

- Search for recent news articles via NewsAPI with real URLs
- Generate compelling LinkedIn posts summarizing trending news
- Suggest relevant image ideas for post enhancement
- FastAPI backend with a simple POST `/generate-post` API endpoint
- Fully documented API with Swagger UI available at `/docs`
- Deployed with secure environment variables on Render

## Technology Stack

| Technology           | Purpose                           |
| -------------------- | -------------------------------- |
| Python + FastAPI     | Backend API service               |
| Google Gemini API    | Large language model for writing |
| LangChain            | AI agent orchestration            |
| NewsAPI              | Reliable news search API          |
| Render               | Cloud hosting and deployment     |

***

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/demanual-ai-assignment.git
cd demanual-ai-assignment
```

2. Create a Python 3.10+ virtual environment and activate it:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with your API keys:

```
GEMINI_API_KEY=your_google_gemini_api_key_here
NEWSAPI_KEY=your_newsapi_key_here
```

5. Run the API locally:

```bash
uvicorn main:app --reload
```

6. Open Swagger UI for testing:  
[http://localhost:8000/docs](http://localhost:8000/docs)

***

## API Usage

### POST `/generate-post`

Use this endpoint to generate a LinkedIn post based on a topic.

- **Request body:** JSON with a `topic` string, e.g.:

```json
{
  "topic": "Artificial Intelligence"
}
```

- **Response body:** JSON containing:

```json
{
  "topic": "Artificial Intelligence",
  "news_sources": [
    "https://news-url-1",
    "https://news-url-2",
    "https://news-url-3"
  ],
  "linkedin_post": "Generated LinkedIn-style post summarizing the news",
  "image_suggestion": "Optional image idea or null"
}
```

***

## Deployment

The app is deployed on **Render** at:  
[https://demanual-ai-assignment.onrender.com](https://demanual-ai-assignment.onrender.com)  
Swagger UI docs: [https://demanual-ai-assignment.onrender.com/docs](https://demanual-ai-assignment.onrender.com/docs)

### Deployment Steps:

- Connect GitHub repo with Render.
- Set environment variables for all API keys securely on Render dashboard.
- Set the startup command:  
  `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Deploy and test.

***

## Future Improvements

- Implement caching layer with Redis or database to reduce redundant requests.
- Add user authentication and rate limiting to secure production API.
- Use asynchronous task queues to handle large request loads.
- Integrate additional news sources or custom search engines.
- Build a React frontend visualizing news URLs and AI-generated posts interactively.

***

## Voice Explanation Notes

- Built an AI API using Google Gemini and LangChain for real-time news summarization.
- Used NewsAPI for reliable, structured news URLs.
- FastAPI backend with robust endpoints and Swagger docs.
- Deployed on Render with environment variables securing API keys.
- For scaling, plan to use caching, async queues, cloud-managed DB, and microservices.

***

Happy coding with Demanual AI! 🚀
