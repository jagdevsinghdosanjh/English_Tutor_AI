from datetime import date, timedelta


def award_xp(db, user_id: int, points: int) -> None:
    """Award practice points and update the learner's level and daily streak."""
    today = date.today()
    user = db.execute(
        "SELECT xp, streak, last_active FROM users WHERE id=?", (user_id,)
    ).fetchone()
    if not user:
        return
    last_active = user["last_active"]
    if last_active == today.isoformat():
        streak = user["streak"]
    elif last_active == (today - timedelta(days=1)).isoformat():
        streak = user["streak"] + 1
    else:
        streak = 1
    xp = user["xp"] + max(0, points)
    level = (
        "Advanced" if xp >= 1500 else
        "Intermediate" if xp >= 750 else
        "Elementary" if xp >= 250 else
        "Beginner"
    )
    db.execute(
        "UPDATE users SET xp=?, coins=coins+?, level=?, streak=?, last_active=? WHERE id=?",
        (xp, max(1, points // 10), level, streak, today.isoformat(), user_id),
    )
