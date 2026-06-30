"""
- Test case 1: 
    + Dữ liệu gửi lên: student_id = "SV001", course_id = 1
    + Kết quả hiện tại: Trả về 200 OK và tạo thêm bản ghi trùng thứ 3 trong danh sách.
    + Kết quả đúng mong muốn: Báo lỗi học viên đã đăng ký khóa học này.
    + Lỗi phát hiện: Không kiểm tra cặp student_id và course_id đã tồn tại (đăng ký trùng).
- Test case 2:
    + Dữ liệu gửi lên: student_id = "SV002", course_id = 1
    + Kết quả hiện tại: Trả về 200 OK và tiếp tục tạo thêm bản ghi trùng thứ 4.
    + Kết quả đúng mong muốn: Báo lỗi học viên đã đăng ký khóa học này
    + Lỗi phát hiện: Không kiểm tra đăng ký trùng và trả sai HTTP Status Code.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]


class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments")
def create_enrollment(enrollment: EnrollmentCreate):
    for i in enrollments:
        if i["student_id"] == enrollment.student_id and i["course_id"] == enrollment.course_id:
            raise HTTPException(
                status_code=400, detail="Học viên đã đăng ký khóa học này")
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }
