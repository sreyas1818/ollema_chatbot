# Ollama Chatbot with FastAPI & Email Workflow

This project is a **local AI chatbot** built using **FastAPI** and **Ollama**, with an **email notification workflow** integrated via **n8n**.  
The chatbot answers user questions using a local LLM and sends the responses via email.

---

## 🚀 Features

- 🤖 AI chatbot powered by **Ollama (local LLM)**
- ⚡ Backend built with **FastAPI**
- 🖥️ Simple web UI using **HTML/CSS**
- 📧 Email automation using **n8n SMTP workflow**
- 🔐 No API keys or passwords exposed in the repository

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI  
- **LLM:** Ollama (Phi)  
- **Frontend:** HTML, CSS  
- **Automation:** n8n  
- **Email:** SMTP via n8n  
- **Version Control:** Git & GitHub  

---

## 📂 Project Structure

```text
ollema_chatbot/
├── templates/        # HTML template files
├── main.py           # FastAPI application entry point
├── gmail.json        # n8n email workflow (no secrets included)
├── .gitignore        # Ignored sensitive/system files
└── README.md         # Project documentation
```
