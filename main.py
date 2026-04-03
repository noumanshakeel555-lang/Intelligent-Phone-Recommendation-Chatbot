from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)

app = FastAPI(title="Samsung Sales Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "Samsung chatbot running"}

@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",       # ← UPDATED to a supported model
            messages=[{"role": "user", "content": req.prompt}],
            max_tokens=200
        )

        return {"response": response.choices[0].message.content}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))