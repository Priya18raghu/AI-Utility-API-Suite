from fastapi import FastAPI, HTTPException

app = FastAPI()

# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "API is working"}

# ---------------- SUMMARIZE ----------------
from fastapi import HTTPException

@app.post("/summarize")
def summarize(text: str):
    if not text:
        raise HTTPException(status_code=400, detail="Text is required")

    # Split into sentences
    sentences = text.split(".")

    # Take first 2 meaningful sentences
    summary_sentences = [s.strip() for s in sentences if s.strip()]

    summary = ". ".join(summary_sentences[:2])

    return {
        "original_length": len(text),
        "summary": summary,
        "note": "Auto-generated summary using simple NLP logic"
    }

# ---------------- TRANSLATE ----------------
from deep_translator import GoogleTranslator
from fastapi import HTTPException

@app.post("/translate")
def translate(text: str, target_language: str):
    if not text:
        raise HTTPException(status_code=400, detail="Text required")

    translated = GoogleTranslator(source='auto', target=target_language.lower()).translate(text)

    return {
        "original_text": text,
        "translated_text": translated,
        "language": target_language
    }
    

# ---------------- EMAIL GENERATION ----------------
from fastapi import HTTPException

@app.post("/generate-email")
def generate_email(name: str, purpose: str, tone: str = "formal"):
    if not name or not purpose:
        raise HTTPException(status_code=400, detail="Missing fields")

    if tone.lower() == "formal":
        email = f"""
Subject: Regarding {purpose}

Dear {name},

I hope this message finds you well.

I am writing to discuss about {purpose}. Kindly let me know your availability to proceed further.

Looking forward to your response.

Best regards,
Your Team
"""

    elif tone.lower() == "casual":
        email = f"""
Hi {name},

Just wanted to talk about {purpose}. Let me know when you're free!

Thanks,
Team
"""

    else:
        email = f"Hi {name}, regarding {purpose}"

    return {
        "email": email.strip()
    }

