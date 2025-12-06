from fastapi import APIRouter, HTTPException        # APIRouter để tạo router riêng, HTTPException để ném lỗi HTTP
from app.schemas.item import Item, ItemCreate       # Import các schema dùng để validate dữ liệu request/response


router = APIRouter(                                 # Tạo 1 router mới (giống nhánh đường)
    prefix="/items",                                # Tự động thêm /items vào mọi route trong file này
    tags=["Items"],                                 # Nhóm API trong Swagger UI
)


fake_db = {}                                        # Fake database: dict lưu dữ liệu dạng {id: item}
current_id = 0                                      # Biến toàn cục dùng để tự tăng id mỗi lần tạo item mới


# @router.post("/", response_model=Item)              # POST /items/ → tạo item mới, trả về kiểu Item
# def create_item(item: ItemCreate):                  # item là body gửi từ client, được validate theo ItemCreate
#     global current_id                               # Dùng biến toàn cục current_id
#     current_id += 1                                 # Tăng id lên 1 mỗi lần tạo mới

#     # Tạo object Item (có thêm id) từ dữ liệu ItemCreate (không có id)
#     new_item = Item(id=current_id, **item.dict())   # item.dict() → chuyển ItemCreate thành dict

#     fake_db[current_id] = new_item                  # Lưu item vào fake_db với key = id
#     return new_item                                 # Trả item mới vừa tạo
@router.post("/", response_model=Item)        # POST /items/ → tạo item mới, trả về dữ liệu theo schema Item
def create_item(item: ItemCreate):            # 'item' chính là body client gửi lên, theo model ItemCreate
    global current_id                         # Cho phép sửa biến toàn cục current_id
    current_id += 1                           # Tăng ID lên 1 cho item mới

    # Tạo object Item theo cách rõ ràng từng field
    new_item = Item(
        id=current_id,                        # Gán ID được tạo bởi server
        name=item.name,                       # Lấy name từ dữ liệu client gửi lên
        price=item.price,                     # Lấy price từ dữ liệu client gửi lên
        description=item.description          # Lấy description từ client (có thể None)
    )

    fake_db[current_id] = new_item            # Lưu item vào fake_db theo key là current_id
    return new_item                           # Trả về item mới theo đúng schema Item


@router.get("/", response_model=list[Item])         # GET /items/ → trả list tất cả item
def list_items():
    return list(fake_db.values())                   # Trả ra danh sách tất cả item (dict.values → list)


@router.get("/{item_id}", response_model=Item)      # GET /items/{item_id} → lấy 1 item theo id
def get_item(item_id: int):                         # item_id là path param kiểu int
    if item_id not in fake_db:                      # Nếu id không tồn tại
        raise HTTPException(                        # Ném lỗi HTTP 404
            status_code=404,
            detail="Item not found"                 # Tin nhắn lỗi trả về client
        )
    return fake_db[item_id]                         # Trả item nếu tồn tại


@router.put("/{item_id}", response_model=Item)      # PUT /items/{item_id} → cập nhật item theo id
def update_item(item_id: int, item: ItemCreate):    # item: body client gửi lên để cập nhật
    if item_id not in fake_db:                      # Nếu id không tồn tại
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )

    # Tạo item mới bằng dữ liệu client + giữ nguyên id cũ
    updated = Item(id=item_id, **item.dict())       # item.dict() là data client gửi lên
    fake_db[item_id] = updated                      # Cập nhật trong fake_db
    return updated                                   # Trả item sau khi update


@router.delete("/{item_id}")                        # DELETE /items/{item_id} → xóa item theo id
def delete_item(item_id: int):
    if item_id not in fake_db:                      # Nếu id không có trong fake_db
        raise HTTPException(
            status_code=404,
            detail="Item not found"
        )
    deleted = fake_db.pop(item_id)                  # Xóa item và lưu item bị xóa vào biến deleted
    return {"message": "Deleted", "item": deleted}  # Trả thông báo + dữ liệu item bị xóa


