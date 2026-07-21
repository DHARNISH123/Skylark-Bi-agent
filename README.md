# 🚀 Skylark BI Agent

An AI-powered Business Intelligence Assistant built using **FastAPI**, **React**, **Google Gemini**, and **Monday.com API**. The application enables users to ask natural language questions about their Monday.com boards and receive intelligent, data-driven business insights.

---

## 📌 Features

- 🤖 AI-powered business assistant using Google Gemini
- 📊 Real-time Monday.com board integration
- 💬 Natural language question answering
- 📈 Executive summaries and business insights
- ⚡ FastAPI REST backend
- ⚛️ React + Vite frontend
- 🔄 Live data retrieval from Monday.com
- 🌐 Responsive user interface

---

## 🏗 Architecture

```
React Frontend
       │
       ▼
 FastAPI Backend
       │
       ▼
Business Engine
       │
       ├──────── Monday.com API
       │
       └──────── Google Gemini AI
```

---

## 🛠 Tech Stack

### Frontend

- React.js
- Vite
- Axios
- CSS

### Backend

- FastAPI
- Python
- Pydantic
- Uvicorn

### AI

- Google Gemini API

### Integrations

- Monday.com GraphQL API

---

## 📂 Project Structure

```
skylark-bi-agent/

├── backend/
│   ├── app/
│   │   ├── ai_agent.py
│   │   ├── business_engine.py
│   │   ├── cleaner.py
│   │   ├── config.py
│   │   ├── main.py
│   │   ├── monday_client.py
│   │   ├── prompts.py
│   │   └── routes.py
│   │
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/DHARNISH123/Skylark-Bi-agent.git
cd Skylark-Bi-agent
```

---

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

## 🔑 Environment Variables

Create a `.env` file inside `backend/`.

```env
MONDAY_API_TOKEN=YOUR_MONDAY_API_TOKEN

DEALS_BOARD_ID=YOUR_BOARD_ID

WORK_ORDER_BOARD_ID=YOUR_BOARD_ID

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

GEMINI_MODEL=gemini-3.5-flash

FRONTEND_ORIGINS=http://localhost:5173
```

---

## 📡 API Endpoints

### Health

```
GET /
```

---

### Chat

```
POST /chat
```

Request

```json
{
    "question":"How many deals are currently open?"
}
```

Example Response

```json
{
    "answer":"There are 351 deals on the Deals board..."
}
```

---

## ✨ Sample Questions

- How many deals are currently open?
- Show delayed work orders.
- Which engineer has the highest workload?
- Give me an executive summary.
- Which deals have the highest value?
- What are today's business risks?

---

## 📸 Screenshots

Add screenshots here.

```
Frontend Dashboard
Chat Interface
Swagger UI
```

---

## 🔒 Security

- API keys stored using `.env`
- Environment variables excluded using `.gitignore`
- No secrets committed to GitHub

---

## 🚀 Future Improvements

- Dashboard analytics
- Interactive charts
- Streaming AI responses
- Authentication
- User management
- Conversation history
- PDF report generation
- Export insights
- Multi-board support

---

## 👨‍💻 Author

**Dharnish V**

B.Tech CSE (Artificial Intelligence & Machine Learning)

JAIN University

GitHub

https://github.com/DHARNISH123

LinkedIn

(Add your LinkedIn profile)

---

## 📄 License

This project is intended for educational and demonstration purposes.