from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from app.dependencies import current_user
from app.database import connect
from app.services.gamification_service import award_xp

router = APIRouter()
QUESTIONS = [
 {"id":1,"question":"She ___ to work every morning.","options":["go","goes","going","gone"],"answer":1,"explanation":"Use ‘goes’ with ‘she’ in the present simple."},
 {"id":2,"question":"Which is a friendly greeting?","options":["How are you?","Where are you going?","What time is it?","How much is this?"],"answer":0,"explanation":"‘How are you?’ is a common friendly greeting."},
 {"id":3,"question":"I ___ breakfast at 8 o’clock yesterday.","options":["have","has","had","having"],"answer":2,"explanation":"‘Yesterday’ tells us to use the past tense: ‘had’."},
 {"id":4,"question":"Choose the correct sentence.","options":["They is happy.","They are happy.","They am happy.","They be happy."],"answer":1,"explanation":"Use ‘are’ with ‘they’."},
 {"id":5,"question":"What is the opposite of ‘early’?","options":["Fast","Late","Soon","First"],"answer":1,"explanation":"The opposite of ‘early’ is ‘late’."}
]


@router.get("")
def quiz():
    return [{k:v for k,v in q.items() if k != "answer" and k != "explanation"} for q in QUESTIONS]


class QuizSubmission(BaseModel):
    answers: list[int] = Field(min_length=1, max_length=20)


@router.post("/submit")
def submit(data: QuizSubmission, user=Depends(current_user)):
    correct = sum(1 for i, answer in enumerate(data.answers[:len(QUESTIONS)]) if answer == QUESTIONS[i]["answer"])
    total = min(len(data.answers), len(QUESTIONS))
    score = round(correct / total * 100) if total else 0
    with connect() as db:
        db.execute("INSERT INTO progress(user_id,activity,score) VALUES(?,?,?)", (user["id"], "Quick quiz", score))
        xp = max(5, correct * 10)
        award_xp(db, user["id"], xp)
    return {"score":score,"correct":correct,"total":total,"xp_earned":xp,
            "answers":[q["answer"] for q in QUESTIONS[:total]],
            "explanations":[q["explanation"] for q in QUESTIONS[:total]]}
