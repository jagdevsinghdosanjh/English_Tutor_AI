from fastapi import APIRouter, Depends
from app.database import connect
from app.dependencies import current_user
from app.services.gamification_service import award_xp

router = APIRouter()


@router.get("")
def get_progress(user=Depends(current_user)):
    with connect() as db:
        scores = db.execute("SELECT activity,score,created_at FROM progress WHERE user_id=? ORDER BY id DESC LIMIT 10", (user["id"],)).fetchall()
        count = db.execute("SELECT COUNT(*) FROM progress WHERE user_id=? AND activity LIKE 'Lesson completed%'", (user["id"],)).fetchone()[0]
        recent = db.execute("SELECT COUNT(*) FROM progress WHERE user_id=? AND created_at >= datetime('now','-7 days')", (user["id"],)).fetchone()[0]
    return {"user":user,"activities":[dict(row) for row in scores],"lessons_completed":count,"weekly_minutes":recent*8}


@router.post("/activity")
def record_activity(data: dict, user=Depends(current_user)):
    activity = str(data.get("activity", "Practice"))[:80]
    score = max(0, min(100, int(data.get("score", 0))))
    with connect() as db:
        db.execute("INSERT INTO progress(user_id,activity,score) VALUES(?,?,?)", (user["id"], activity, score))
        xp_earned = 15 if activity.lower().startswith("lesson completed") else 5
        award_xp(db, user["id"], xp_earned)
    return {"saved":True,"xp_earned":xp_earned}
