from fastapi import FastAPI
from pydantic import BaseModel

from src.pipeline import process_transcript


app = FastAPI(
    title="YUBI Customer Transcript API",
    description="API for processing customer service transcripts",
    version="1.0.0",
)


class TranscriptRequest(BaseModel):
    transcript: str


@app.get("/")
def root():
    return {
        "message": "YUBI API is running"
    }


@app.post("/process")
def process(request: TranscriptRequest):
    return process_transcript(request.transcript)