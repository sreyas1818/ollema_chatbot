from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import requests

app = FastAPI()
templates = Jinja2Templates(directory="templates")

OLLAMA_URL = "http://localhost:11434/api/generate"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/chatbot-mail"


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    message = data.get("message", "").strip()

    if not message:
        return {"reply": "Please type a question"}

    # ✅ STRICT boolean
    send_mail = True if "send mail" in message.lower() else False

    # Clean question
    clean_question = message.lower().replace("send mail", "").strip()

    # Call Ollama
    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi",
            "prompt": clean_question,
            "stream": False
        },
        timeout=60
    )

    answer = res.json().get("response", "")

    # 🔴 DEBUG PRINT (IMPORTANT)
    print("SEND_MAIL VALUE:", send_mail, type(send_mail))

    # Send to n8n
    requests.post(
        N8N_WEBHOOK_URL,
        json={
            "question": clean_question,
            "answer": answer,
            "send_mail": send_mail
        },
        timeout=5
    )

    return {"reply": answer}
