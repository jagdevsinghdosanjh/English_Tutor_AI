from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import connect
from app.dependencies import current_user

router = APIRouter()
STARTER_WORDS = [
 {"word":"curious","meaning":"wanting to know or learn something","example":"I’m curious about how this works."},
 {"word":"confident","meaning":"feeling sure about your ability","example":"She feels confident speaking English."},
 {"word":"improve","meaning":"to become or make something better","example":"Practising a little every day can improve your English."}
]


@router.get("")
def list_words(user=Depends(current_user)):
    with connect() as db:
        words = db.execute("SELECT id,word,meaning,example FROM vocabulary WHERE user_id=? ORDER BY id DESC", (user["id"],)).fetchall()
    return [dict(w) for w in words] or STARTER_WORDS


class Word(BaseModel):
    word: str = Field(min_length=1, max_length=80)
    meaning: str = Field(min_length=1, max_length=240)
    example: str = Field(default="", max_length=300)


@router.post("")
def add_word(data: Word, user=Depends(current_user)):
    with connect() as db:
        try:
            cursor = db.execute("INSERT INTO vocabulary(user_id,word,meaning,example) VALUES(?,?,?,?)", (user["id"], data.word.strip(), data.meaning.strip(), data.example.strip()))
        except Exception:
            raise HTTPException(status_code=409, detail="You already saved this word")
    return {"id":cursor.lastrowid, **data.model_dump()}
