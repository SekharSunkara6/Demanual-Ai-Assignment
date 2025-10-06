from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from models import PostRequest, PostResponse
from ai_agent import fetch_news_and_generate_post

app = FastAPI(title="Demanual AI LinkedIn Post Generator")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
      <head>
        <title>Demanual AI LinkedIn Post Generator</title>
      </head>
      <body>
        <h1>Demanual AI LinkedIn Post Generator</h1>
        <p>Welcome! Use the <a href="/docs">API docs</a> page to generate LinkedIn posts from news topics.</p>
      </body>
    </html>
    """

@app.post("/generate-post", response_model=PostResponse)
async def generate_post(req: PostRequest):
    news_sources, linkedin_post, image_suggestion = fetch_news_and_generate_post(req.topic)
    return PostResponse(
        topic=req.topic,
        news_sources=news_sources,
        linkedin_post=linkedin_post,
        image_suggestion=image_suggestion
    )
