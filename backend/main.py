
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
from datetime import datetime, timezone
import os

from agents.manager import run_research
from database import research_collection, test_connection

load_dotenv()

app = FastAPI(title="ResearchMind AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

MODEL = "gemini-3.5-flash-lite"


class ResearchRequest(BaseModel):
    topic: str


def ask_ai(prompt):
    if client is None:
        raise ValueError("Gemini API key is missing.")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text or "No response generated."


@app.get("/")
def home():
    return {"message": "Welcome to ResearchMind AI"}


@app.get("/api/db-status")
def database_status():
    try:
        test_connection()
        return {"status": "MongoDB Connected Successfully!"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))


@app.post("/api/research")
def generate_research(request: ResearchRequest):

    topic = request.topic.strip()

    if not topic:
        raise HTTPException(
            status_code=400,
            detail="Please enter a research topic."
        )

    try:
        result = run_research(topic, ask_ai)

        document = {
            "topic": topic,
            "research": result["research"],
            "analysis": result["analysis"],
            "fact_check": result["fact_check"],
            "report": result["report"],
            "created_at": datetime.now(timezone.utc)
        }

        saved = research_collection.insert_one(document)

        result["id"] = str(saved.inserted_id)
        result["message"] = "Research completed and saved to MongoDB"

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/history")
def get_history():
    try:
        reports = list(
            research_collection.find(
                {},
                {"_id": 1, "topic": 1, "created_at": 1}
            ).sort("created_at", -1)
        )

        for report in reports:
            report["id"] = str(report.pop("_id"))

            if report.get("created_at"):
                report["created_at"] = report["created_at"].isoformat()

        return {"history": reports}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
