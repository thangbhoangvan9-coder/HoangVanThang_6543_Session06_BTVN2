from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


class Student(BaseModel):
    code: str
    name: str
    email: str
    age: int


@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = students

    if keyword:
        result = [
            s for s in result
            if keyword.lower() in s["name"].lower()
            or keyword.lower() in s["code"].lower()
            or keyword.lower() in s["email"].lower()
        ]

    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]
    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return result



@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    return {"message": "Không tìm thấy học viên"}



@app.post("/students")
def add_student(student: Student):

    if student.name.strip() == "":
        return {"message": "Tên không được để trống"}
    if student.email.strip() == "":
        return {"message": "Email không được để trống"}
    if student.age <= 0:
        return {"message": "Tuổi phải lớn hơn 0"}
    for s in students:
        if s["code"] == student.code:
            return {"message": "Mã học viên đã tồn tại"}

    new_student = {
        "id": len(students) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "message": "Thêm học viên thành công",
        "data": new_student
    }



@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student.name.strip() == "":
        return {"message": "Tên không được để trống"}
    if student.email.strip() == "":
        return {"message": "Email không được để trống"}
    if student.age <= 0:
        return {"message": "Tuổi phải lớn hơn 0"}
    for s in students:
        if s["code"] == student.code and s["id"] != student_id:
            return {"message": "Mã học viên đã tồn tại"}

    for s in students:
        if s["id"] == student_id:
            s["code"] = student.code
            s["name"] = student.name
            s["email"] = student.email
            s["age"] = student.age

            return {
                "message": "Cập nhật thành công",
                "data": s
            }

    return {"message": "Không tìm thấy học viên"}



@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Xóa học viên thành công"}

    return {"message": "Không tìm thấy học viên"}