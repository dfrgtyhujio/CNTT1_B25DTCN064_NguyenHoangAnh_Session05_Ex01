# --- TEST CASE 1 ---
# Dữ liệu gửi lên: code = "SP001", name = "MacBook", price = 30000000, stock = 5
# Kết quả hiện tại: Hệ thống vẫn tạo thành công sản phẩm mới có mã SP001 và trả về HTTP 200 OK.
# Kết quả đúng mong muốn: Hệ thống phải chặn lại và báo lỗi mã sản phẩm đã tồn tại (HTTP 400 Bad Request).
# Lỗi phát hiện: API hoàn toàn không kiểm tra trùng mã sản phẩm (code) trước khi lưu vào danh sách.

# --- TEST CASE 2 ---
# Dữ liệu gửi lên: code = "SP002", name = "Bàn phím", price = 1200000, stock = 20
# Kết quả hiện tại: Hệ thống vẫn tạo thành công sản phẩm mới có mã SP002 và trả về HTTP 200 OK.
# Kết quả đúng mong muốn: Hệ thống phải từ chối và báo lỗi trùng mã sản phẩm (HTTP 400 Bad Request).
# Lỗi phát hiện: Cho phép trùng lặp thuộc tính định danh duy nhất (unique code) của sản phẩm trong hệ thống.

# --- TEST CASE 3 ---
# Dữ liệu gửi lên: Gửi bất kỳ request hợp lệ nào chưa từng tồn tại (Ví dụ: code = "SP003")
# Kết quả hiện tại: Trả về HTTP status code 200 OK.
# Kết quả đúng mong muốn: Trả về HTTP status code 201 Created.
# Lỗi phát hiện: API trả sai HTTP Status Code tiêu chuẩn theo thiết kế của phương thức POST khi tạo mới tài nguyên thành công.


from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products", status_code = 201)
def create_product(product: ProductCreate):
    
    for p in products:
        if p["code"] == product.code:
            raise HTTPException(
                status_code = 400,
                detail = "Mã sản phẩm đã tồn tại trong hệ thống."
            )
            
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    
    return {
        "message": "Create product successfully",
        "data": new_product
    }
