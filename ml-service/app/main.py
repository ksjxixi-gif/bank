from fastapi import FastAPI
from app.api import inference

app = FastAPI(
    title="BankWeb ML Service",
    description="A service for speech-to-text, text-to-speech, and language model inference.",
    version="0.1.0",
)

app.include_router(inference.router, prefix="/api", tags=["inference"])

@app.get("/health")
async def health():
    """
    Health check endpoint to verify that the service and its components are running.
    """
    # In a real application, you would check the status of each service (STT, TTS, LLM, etc.)
    return {"status": "ok", "services": ["stt", "tts", "llm", "vec"]}
