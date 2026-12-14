from fastapi import APIRouter, Header
from pydantic import BaseModel, Field
from app.database import connect, row_dict
from app.utils.token import get_user_id
from app.services.ai_tutor_service import reply
from app.services.gamification_service import award_xp

router = APIRouter()


class ChatMessage(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


@router.post("/chat")
def chat(data: ChatMessage, authorization: str | None = Header(default=None)):
    user_id = get_user_id(authorization.removeprefix("Bearer ")) if authorization and authorization.startswith("Bearer ") else None
    level = "Beginner"
    if user_id:
        with connect() as db:
            user = row_dict(db.execute("SELECT id,level FROM users WHERE id=?", (user_id,)).fetchone())
            if user:
                level = user["level"]
                award_xp(db, user_id, 5)
    return {"reply": reply(data.message, level), "xp_earned": 5}
