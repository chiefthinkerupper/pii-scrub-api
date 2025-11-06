import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="PII Scrub API")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(\+?\d[\d\-\s]{7,}\d)")
URL_RE   = re.compile(r"\bhttps?://[^\s]+", re.IGNORECASE)

class ScrubRequest(BaseModel):
    text: str

@app.post("/scrub")
def scrub(req: ScrubRequest):
    t = EMAIL_RE.sub("[EMAIL]", req.text)
    t = PHONE_RE.sub("[PHONE]", t)
    t = URL_RE.sub("[URL]", t)
    return {"clean_text": t}
