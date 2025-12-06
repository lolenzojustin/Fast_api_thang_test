from fastapi import Header, HTTPException

def get_token(x_token: str = Header(...)):
    if x_token != "mysecret":
        raise HTTPException(status_code=401, detail="Invalid Token")
    return x_token
