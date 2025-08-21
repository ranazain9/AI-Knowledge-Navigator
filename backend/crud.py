from sqlalchemy.orm import Session
from backend import models

def create_project(db: Session, filename: str, filepath: str):
    project = models.Project(filename=filename, filepath=filepath)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()

def create_analysis(db: Session, project_id: int, result: str):
    analysis = models.Analysis(project_id=project_id, result=result)
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis

def get_analysis(db: Session, analysis_id: int):
    return db.query(models.Analysis).filter(models.Analysis.id == analysis_id).first()
