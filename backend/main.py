from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from backend import routes

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="ECO VISION API", description="API intelligente de detection et classification des dechets", version="1.0.0")

app.mount("/css", StaticFiles(directory=FRONTEND_DIR / "css"), name="css")
app.mount("/js", StaticFiles(directory=FRONTEND_DIR / "js"), name="js")
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")

app.include_router(routes.router)

@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/detection")
def detection():
    return FileResponse(FRONTEND_DIR / "detection.html")

@app.get("/historique")
def historique():
    return FileResponse(FRONTEND_DIR / "historique.html")

@app.get("/statistiques")
def statistiques():
    return FileResponse(FRONTEND_DIR / "statistiques.html")