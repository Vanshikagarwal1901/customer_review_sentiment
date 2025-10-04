from fastapi import APIRouter, BackgroundTasks
from backend.app.ml.ensemble import Ensemble

router = APIRouter()
ensemble = Ensemble()

@router.post("/ingest")
async def ingest(payload: dict, background_tasks: BackgroundTasks):
    text = payload.get("text", "")
    result = ensemble.predict(text)
    # background_tasks.add_task(...)  # later: enqueue DB/alert processing
    return {"status": "accepted", "prediction": result}
