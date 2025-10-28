from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from .models import IngestInput, PredictOutput, UpdateInput
from .state import GlobalState
from .engine import CTGFEngine
from .prana import PRANA
from .utils import jsonable, now_utc

app = FastAPI(title="CTGF — Cognitive-Topological Gradient Forecasting",
              version="0.1.0",
              description="Forecast structural gradients of inner architecture (Attractor Shift, Meaning Migration, Elasticity Window, Rigidity Spike, Torsion Risk)")

STATE = GlobalState()
ENGINE = CTGFEngine(state=STATE)
CAL = PRANA(state=STATE)

@app.get("/health")
def health():
    return {"status": "ok", "time": now_utc()}

@app.post("/ctgf/ingest")
def ingest(payload: IngestInput):
    try:
        entry_id = STATE.add_entry(payload)
        return {"ok": True, "entry_id": entry_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ctgf/predict", response_model=PredictOutput)
def predict():
    try:
        result = ENGINE.predict()
        return JSONResponse(content=jsonable(result))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ctgf/update")
def update(payload: UpdateInput):
    try:
        CAL.update(payload)
        return {"ok": True}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
