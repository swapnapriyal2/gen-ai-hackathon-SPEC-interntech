from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CurriculumRequest(BaseModel):
    skill: str
    level: str
    semesters: int
    weekly_hours: str   # 👈 change from int to str
    industry: str

@app.get("/")
def root():
    return {"message": "API is working"}

@app.post("/api/generate-curriculum")
def generate_curriculum(request: CurriculumRequest):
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
