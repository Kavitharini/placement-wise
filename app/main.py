from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from pymongo import MongoClient
from app.services.pdf_parser import extract_resume_text
from app.services.gemini_service import analyze_resume
import shutil
import os

load_dotenv()

app = FastAPI(title="PlaceWise AI")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = MongoClient(os.getenv("MONGO_URI"))
db = client["placement_db"]


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/health")
def health():
    try:
        client.admin.command("ping")
        return {
            "status": "ok",
            "mongo": "connected"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.post("/analyze")
async def analyze_resume_api(
    file: UploadFile = File(...),
    company: str = Form(...),
    job_description: str = Form(...)
):

    os.makedirs("uploads", exist_ok=True)

    path = f"uploads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume = extract_resume_text(path)

    result = analyze_resume(
        resume,
        company,
        job_description
    )

    db.analyses.insert_one({
        "company": company,
        "resume": file.filename,
        "analysis": result
    })

    return result