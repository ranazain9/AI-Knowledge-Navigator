# backend/routers/analysis.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Project
from backend.models import Base, Analysis  # Make sure Analysis model exists
from crew.crew import get_crew, read_pdf_content
import os

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"]
)

@router.post("/run/{project_id}")
def run_analysis(project_id: int, db: Session = Depends(get_db)):
    try:
        # 1️⃣ Fetch project from DB
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")

        # 2️⃣ Build PDF file path
        file_path = os.path.join("uploads", project.filename)
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="PDF file not found on server")

        # 3️⃣ Read PDF content
        pdf_content = read_pdf_content(file_path)
        if not pdf_content.strip():
            raise HTTPException(status_code=400, detail="PDF file is empty or unreadable")

        # 4️⃣ Initialize CrewAI and run analysis
        crew = get_crew(pdf_content)
        result = crew.kickoff()  # Runs all tasks defined in your Crew

        # 5️⃣ Save analysis result to DB
        analysis_entry = Analysis(project_id=project_id, result=result)
        db.add(analysis_entry)
        db.commit()
        db.refresh(analysis_entry)

        # 6️⃣ Return response
        return {
            "project_id": project_id,
            "analysis_id": analysis_entry.id,
            "status": "completed",
            "result": result
        }

    except Exception as e:
        # Return detailed error for debugging
        raise HTTPException(status_code=500, detail=str(e))
