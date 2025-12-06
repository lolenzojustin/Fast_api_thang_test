from fastapi import FastAPI           # lấy class FastAPI
from app.routers import items         # import router items (các API con)

app = FastAPI()                       # tạo ứng dụng FastAPI chính

# GẮN ROUTER VÀO APP
app.include_router(items.router)      # nói: "nối các đường items vào app /items/..."

@app.get("/")                         # API GET cho đường / (trang chủ)
def root():
    return {"message": "FastAPI Project Ready!"}

