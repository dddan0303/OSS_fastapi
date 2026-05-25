from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import json

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "courses.json"

class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

# GET /courses
# 전체 수강 기록 조회
@app.get("/courses")
def get_courses():
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

# POST /courses
# 새로운 수강 기록 추가
@app.post("/courses")
def add_course(course: Course):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    data.append({

        "course_name": course.course_name,
        "year": course.year,
        "semester": course.semester,
        "grade": course.grade
    })
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return {
        "message": "새로운 과목이 추가되었습니다."
    }