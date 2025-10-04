from fastapi import FastAPI
from pydantic import BaseModel
from .model import analyze_text
from .alerts import send_alert
import threading

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"message": "Customer Sentiment Alert Backend is running 🚀"}

@app.post("/analyze")
def analyze_sentiment(request: TextRequest):
    result = analyze_text(request.text)
    alert_triggered = False

    # Trigger alert for highly negative reviews
    if result["label"] == "NEGATIVE" and result["score"] > 0.90:
        alert_triggered = True

        # Send alert in background thread
        threading.Thread(
            target=send_alert,
            args=(
                request.text,
                result["label"],
                result["score"],
                result["urgency"],
                result["recommendation"],
                "avanshika190@gmail.com"  # recipient email
            )
        ).start()

    return {
        "input": request.text,
        "sentiment": result["label"],
        "confidence": result["score"],
        "urgency": result["urgency"],
        "recommendation": result["recommendation"],
        "alert_triggered": alert_triggered
    }
