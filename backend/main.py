
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Initialisation de FastAPI
app = FastAPI(
    title="ECO VISION API",
    description="API intelligente de détection et classification des déchets",
    version="1.0.0"
)

# Fichiers CSS, JavaScript et images
app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css"),
    name="css"
)

app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js"),
    name="js"
)

app.mount(
    "/assets",
    StaticFiles(directory=FRONTEND_DIR / "assets"),
    name="assets"
)


# Page d'accueil
@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


# Vérification du serveur
@app.get("/api/health")
def health():
    return {
        "application": "ECO VISION",
        "status": "online",
        "message": "Backend opérationnel"
    }


# Catégories de déchets
@app.get("/api/classes")
def get_classes():
    return {
        "classes": [
            "cardboard",
            "glass",
            "metal",
            "paper",
            "plastic",
            "trash"
        ]
    }
