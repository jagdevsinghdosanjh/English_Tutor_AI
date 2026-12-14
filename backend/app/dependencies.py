from fastapi import Header, HTTPException
from app.database import connect, row_dict
from app.utils.token import get_user_id


def current_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Please sign in to continue")
    user_id = get_user_id(authorization.removeprefix("Bearer "))
    if not user_id:
        raise HTTPException(status_code=401, detail="Your session has expired. Please sign in again")
    with connect() as db:
        user = row_dict(db.execute("SELECT id,name,email,level,xp,coins,streak FROM users WHERE id=?", (user_id,)).fetchone())
    if not user:
        raise HTTPException(status_code=401, detail="Account not found")
    return user
