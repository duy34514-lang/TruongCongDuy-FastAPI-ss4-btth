from typing import Optional
from fastapi import FastAPI, HTTPException
app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/courses")
def display():
    return {
        "message": "lấy danh sách thành công",
        "data": courses
    }


@app.get("/courses/search")
def search_courses(
    mode: Optional[str] = None,
    category: Optional[str] = None
):

    result = courses

    if mode:
        result = [course for course in result if course["mode"] == mode]

    if category:
        result = [course for course in result if course["category"] == category]

    return {
        "data": result
    }


@app.get("/courses/{course_id}")
def vourse_detel(course_id: int):
    flag = True
    for item in courses:
        if item["id"] == course_id:
            flag = False
            return item
    if flag:
        return {
            "messager": "không tìm thấy khóa học"
        }
