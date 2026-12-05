
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from app.agent import ask_weather_agent

# Create FastAPI application
app = FastAPI()

# Configure HTML templates
templates = Jinja2Templates(directory="templates")


# Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Chat endpoint
@app.post("/chat")
async def chat(request: Request):

    data = await request.json()

    question = data.get("question", "").strip()

    if not question:
        return {"error": "Please enter a question."}

    # Call AI weather agent
    response = ask_weather_agent(question)

    return {"response": response}
