# 🧠 AI Fact Checker for Vernacular News

A modern AI-powered web application that verifies the authenticity of news and statements across multiple languages including **English, Telugu, Hindi, and Tamil**.

---

## 🚀 Features

* 🌐 Multilingual support (English, Telugu, Hindi, Tamil)
* ⚡ Real-time fact checking
* 🎨 Modern animated UI with glowing effects
* 🔍 Backend-powered verification system
* 🧩 Modular architecture (Frontend + Backend)
* 💡 Demo fallback when backend data is unavailable

---

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3 (Modern UI + Animations)
* JavaScript (Async API calls)

### Backend

* FastAPI (Python)
* Pydantic (Data validation)
* Uvicorn (ASGI server)

---

## 📁 Project Structure

```
factcheck-ai/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── services/
│   │   ├── core/
│   │   └── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   └── facts.json
│
└── README.md
```

---

## ⚙️ How to Run the Project

### 1️⃣ Backend Setup

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### 2️⃣ Frontend Setup

```bash
cd frontend
python -m http.server 5500
```

Open in browser:

```
http://localhost:5500
```

---

## 🔄 API Endpoint

### POST `/check`

#### Request:

```json
{
  "text": "The earth is flat"
}
```

#### Response:

```json
{
  "result": "false"
}
```

---

## 🎯 How It Works

1. User enters a statement
2. Frontend sends request to FastAPI backend
3. Backend processes using fact-check logic / dataset
4. Response is returned as TRUE or FALSE
5. UI displays result with animations and glow effects

---

## 🌟 Future Enhancements

* 🤖 Integration with real-time APIs (Twitter / News APIs)
* 🧠 AI/ML-based fact verification models
* ☁️ Deployment to cloud (Render / Vercel)
* 📊 Confidence score and explanation system

---

## 👨‍💻 Author

**Sidharth**
AI Enthusiast & Developer 
Cybersecurity Student

---

## 📌 Note

This project is built for academic and demonstration purposes. The fact-checking logic can be extended using advanced AI models for real-world deployment.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
