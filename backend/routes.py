import json
from pathlib import Path
from fastapi import APIRouter, File, HTTPException, Query, UploadFile
from database import db_manager

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
UPLOADS_DIR = BASE_DIR / "uploads"
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
CLASSES = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]

def _status(name):
    return "idle" if (MODELS_DIR / name).exists() else "missing"

@router.get("/api/health")
def health():
    return {"application": "ECO VISION", "status": "online", "message": "Backend operationnel", "models": {"detector": _status("best.pt"), "classifier": _status("classifier.pt")}}

@router.get("/api/classes")
def get_classes():
    return {"classes": CLASSES}

@router.post("/api/detect")
async def detect(file: UploadFile = File(...), confidence: float = Query(0.25)):
    if not (MODELS_DIR / "best.pt").exists():
        raise HTTPException(status_code=503, detail="Modele introuvable")
    return {"detections": []}

@router.post("/api/classify")
async def classify(file: UploadFile = File(...)):
    if not (MODELS_DIR / "classifier.pt").exists():
        raise HTTPException(status_code=503, detail="Modele introuvable")
    return {"classification": None, "confidence": 0.0}

@router.post("/api/analyses/detect")
async def analyse(file: UploadFile = File(...), confidence: float = Query(0.25)):
    content = await file.read()
    (UPLOADS_DIR / file.filename).write_bytes(content)
    aid = db_manager.add_analysis(file.filename, json.dumps([]), json.dumps(None))
    return {"id": aid, "filename": file.filename, "detections": [], "classification": None}

@router.get("/api/analyses")
def list_analyses():
    rows = db_manager.list_analyses()
    for r in rows:
        r["detections"] = json.loads(r["detections"] or "[]")
        r["classification"] = json.loads(r["classification"] or "null")
    return {"analyses": rows}

@router.get("/api/analyses/{analysis_id}")
def get_analysis(analysis_id: int):
    row = db_manager.get_analysis(analysis_id)
    if not row:
        raise HTTPException(status_code=404, detail="Analyse introuvable")
    row["detections"] = json.loads(row["detections"] or "[]")
    row["classification"] = json.loads(row["classification"] or "null")
    return row

@router.get("/api/statistics")
def statistics():
    return db_manager.stats()