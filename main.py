from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class UserQuery(BaseModel):
    message: str

@app.post("/ask")
def ask_bot(q: UserQuery):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional Python tutor. Answer only Python basics questions clearly."
            },
            {
                "role": "user",
                "content": q.message
            }
        ],
        max_tokens=200
    )
    return {"answer": response.choices[0].message.content}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
