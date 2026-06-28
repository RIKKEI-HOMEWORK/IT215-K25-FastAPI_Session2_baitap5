from fastapi import FastAPI

app = FastAPI()

# ==========================================================
# PHẦN 1: THIẾT KẾ KIẾN TRÚC ROUTING
# ==========================================================

# Chủ đề:
# Quản lý Sinh viên

# ----------------------------------------------------------
# Danh sách endpoint
#
# Method     Endpoint                 Mục đích
# ----------------------------------------------------------
# GET        /students                Lấy danh sách sinh viên
# GET        /students/detail         Xem chi tiết sinh viên
# POST       /students                Thêm sinh viên mới
# PUT        /students/update         Cập nhật thông tin sinh viên
# DELETE     /students/delete         Xóa sinh viên
# GET        /students/statistics     Xem thống kê sinh viên
#
# Endpoint mở rộng
#
# GET        /students/active         Danh sách sinh viên đang học
# GET        /students/top-score      Danh sách sinh viên điểm cao
#
# ==========================================================


# ==========================================================
# GET /students
# Lấy danh sách sinh viên
# ==========================================================
@app.get("/students")
def get_students():
    return {
        "message": "Lấy danh sách sinh viên thành công"
    }


# ==========================================================
# GET /students/detail
# Xem chi tiết sinh viên
# ==========================================================
@app.get("/students/detail")
def get_student_detail():
    return {
        "message": "Xem chi tiết sinh viên"
    }


# ==========================================================
# POST /students
# Thêm sinh viên mới
# ==========================================================
@app.post("/students")
def create_student():
    return {
        "message": "Thêm sinh viên thành công"
    }


# ==========================================================
# PUT /students/update
# Cập nhật sinh viên
# ==========================================================
@app.put("/students/update")
def update_student():
    return {
        "message": "Cập nhật thông tin sinh viên thành công"
    }


# ==========================================================
# DELETE /students/delete
# Xóa sinh viên
# ==========================================================
@app.delete("/students/delete")
def delete_student():
    return {
        "message": "Xóa sinh viên thành công"
    }


# ==========================================================
# GET /students/statistics
# Thống kê sinh viên
# ==========================================================
@app.get("/students/statistics")
def get_student_statistics():
    return {
        "message": "Thống kê sinh viên"
    }


# ==========================================================
# ENDPOINT MỞ RỘNG 1
# GET /students/active
# Danh sách sinh viên đang học
# ==========================================================
@app.get("/students/active")
def get_active_students():
    return {
        "message": "Danh sách sinh viên đang học"
    }


# ==========================================================
# ENDPOINT MỞ RỘNG 2
# GET /students/top-score
# Danh sách sinh viên có điểm cao
# ==========================================================
@app.get("/students/top-score")
def get_top_students():
    return {
        "message": "Danh sách sinh viên có điểm cao"
    }