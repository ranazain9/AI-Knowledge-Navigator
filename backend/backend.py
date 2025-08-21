from fastapi import FastAPI
from backend.routers import projects, analysis
from backend.database import Base, engine

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project Analyzer API")

# Register routers
app.include_router(projects.router, prefix="/projects", tags=["Projects"])
app.include_router(analysis.router, prefix="/analysis", tags=["Analysis"])

@app.get("/")
def root():
    return {"message": "Project Analyzer Backend Running 🚀"}
