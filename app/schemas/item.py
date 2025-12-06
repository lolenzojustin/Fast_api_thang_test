from pydantic import BaseModel        # Import BaseModel – lớp gốc để tạo model (schema) cho dữ liệu


class ItemBase(BaseModel):            # Tạo class ItemBase kế thừa BaseModel (model mẫu cơ bản của Item)
    name: str                         # Thuộc tính 'name', kiểu dữ liệu string – bắt buộc phải có
    price: float                      # Thuộc tính 'price', kiểu float – bắt buộc
    description: str | None = None    # Thuộc tính 'description', có thể là string hoặc None
                                      # Mặc định là None → nghĩa là không bắt buộc phải gửi


class ItemCreate(ItemBase):           # Model ItemCreate kế thừa từ ItemBase
    pass                              # Không thêm thuộc tính mới → dùng nguyên ItemBase
                                      # Model này dùng khi CLIENT gửi dữ liệu để tạo item mới


class Item(ItemBase):                 # Model Item cũng kế thừa ItemBase
    id: int                           # Thêm thuộc tính 'id' – đây là ID của Item (do server tạo)
                                      # Model này dùng khi SERVER trả dữ liệu về cho client

