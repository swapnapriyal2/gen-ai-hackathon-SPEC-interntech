from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Pydantic model for validation
class CurriculumRequest(BaseModel):
    skill: str
    level: str
    semesters: int
    weekly_hours: str
    industry: str

@app.get("/")
def root():
    return {"message": "Welcome to the Curriculum Generator API"}

@app.post("/api/generate-curriculum")
def generate_curriculum(request: CurriculumRequest):
    # Use a list instead of a set
    courses = [
        f"Intro to {request.skill}",
        f"Advanced {request.skill} Techniques",
        f"{request.skill} Project and Research"
    ]
    return {
        "skill": request.skill,
        "level": request.level,
        "semesters": request.semesters,
        "weekly_hours": request.weekly_hours,
        "industry": request.industry,
        "courses": courses
    }
