from fastapi import APIRouter, HTTPException
from app.schemas.item import Item, ItemCreate   # ItemCreate: dữ liệu client gửi lên. Item: dữ liệu trả về.

router = APIRouter(
    prefix="/items",      # Tất cả API trong file này sẽ bắt đầu bằng /items
    tags=["Items"],       # Nhóm trong Swagger
)

# Fake database: lưu dữ liệu vào dictionary
fake_db = {}
current_id = 0           # Biến toàn cục để tạo id tự động


# ========================
# TẠO ITEM (POST)
# ========================
@router.post("/")
def create_item(item: ItemCreate):   
    global current_id
    current_id += 1      # mỗi lần tạo thì id tăng thêm 1

    # Tạo object Item theo kiểu dễ hiểu (từng dòng)
    new_item = Item(
        id=current_id,
        name=item.name,
        price=item.price,
        description=item.description
    )

    # Lưu vào fake_db
    fake_db[current_id] = new_item
    
    # Trả kết quả
    return new_item


# ========================
# LẤY DANH SÁCH TẤT CẢ ITEM (GET)
# ========================
@router.get("/")
def list_items():
    # fake_db.values() là tất cả item, nhưng là dict_values → đổi thành list cho dễ đọc
    return list(fake_db.values())


# ========================
# LẤY 1 ITEM THEO ID (GET)
# ========================
@router.get("/{item_id}")
def get_item(item_id: int):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")

    return fake_db[item_id]


# ========================
# CẬP NHẬT ITEM THEO ID (PUT)
# ========================
@router.put("/{item_id}")
def update_item(item_id: int, item: ItemCreate):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")

    # Tạo item mới với id giữ nguyên
    updated_item = Item(
        id=item_id,
        name=item.name,
        price=item.price,
        description=item.description
    )

    fake_db[item_id] = updated_item
    return updated_item


# ========================
# XÓA ITEM THEO ID (DELETE)
# ========================
@router.delete("/{item_id}")
def delete_item(item_id: int):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = fake_db.pop(item_id)
    return {
        "message": "Item deleted successfully",
        "item": deleted_item
    }
