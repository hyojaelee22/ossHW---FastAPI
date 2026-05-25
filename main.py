# from fastapi import FastAPI
# import uvicorn
# app = FastAPI()

# @app.get("/")
# async def welcome() -> dict:
#   return {
#     "msg" : "hello world?"
#   }

# if __name__ == '__main__':
#   uvicorn.run("main:app", host = "0.0.0.0", port = 8000, reload = True)




from fastapi import FastAPI
from pydantic import BaseModel
import json
import os
import uvicorn

app = FastAPI()

DATA_FILE = os.path.join(os.path.dirname(__file__), "courses.json")


# Pydantic 모델 정의
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str


# JSON 파일 읽기 함수
def load_courses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# JSON 파일 저장 함수
def save_courses(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.get("/")
async def welcome() -> dict:
    return {"msg": "hi my name is thomas how are you"}


# GET /courses — 전체 수강기록 반환
@app.get("/courses")
def get_courses():
    courses = load_courses()
    return courses


# POST /courses — 새 수강기록 추가
@app.post("/courses")
def add_course(course: Course):
    courses = load_courses()
    courses.append(course.model_dump())
    save_courses(courses)
    return {"message": "추가 완료", "added": course}


if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)