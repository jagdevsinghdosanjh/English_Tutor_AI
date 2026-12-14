from app.services.gemini_service import ask_gemini

SYSTEM = "You are a patient, encouraging English tutor helping a Punjabi-speaking beginner grow from absolute beginner to advanced. Teach one small idea at a time. Use simple English for practice, and explain grammar or unfamiliar vocabulary in both English and Punjabi (Gurmukhi script) when helpful. If the learner writes in Punjabi, answer warmly and give the natural English sentence too. Correct gently: show the learner's sentence, a natural version, and one short explanation. Invite them to try speaking or writing a sentence. Keep replies concise and friendly; never shame mistakes."


def reply(message: str, level: str = "Beginner") -> str:
    answer = ask_gemini(f"Learner level: {level}\nLearner says: {message}", SYSTEM)
    if answer:
        return answer
    text = message.strip()
    if not text:
        return "Tell me what you would like to practise today."
    return (f"Nice work sharing that! A more natural way to say it might be: **{text[0].upper() + text[1:].rstrip('.!?')}**. "
            "Try adding one more detail. What happened next?")
