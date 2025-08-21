from fastapi import APIRouter, UploadFile, File, Depends
from backend import crud, models, database
from crew.crew import read_pdf_content
from crew.crew import get_crew
from sqlalchemy.orm import Session
from pathlib import Path

router = APIRouter()

@router.post("/upload/")
async def upload_project(file: UploadFile = File(...), db: Session = Depends(database.get_db)):
    # Save file
    upload_path = Path("uploads") / file.filename
    upload_path.parent.mkdir(exist_ok=True)
    with open(upload_path, "wb") as f:
        f.write(await file.read())

    # Save project in DB
    project = crud.create_project(db, filename=file.filename, filepath=str(upload_path))
    return {"id": project.id, "filename": project.filename}
