# AI SQL Query Generator (with Execution Engine)

An AI-powered application that converts natural language into SQL queries and executes them on a real database.

---

## 🚀 Features

- Convert plain English → SQL queries
- Supports real database execution (SQLite)
- Displays query results instantly
- Generates explanations for SQL logic
- Simple product-style UI
- End-to-end AI + backend system

---

## 🧠 What makes this project special

This is not just a query generator.

It:
- Understands user intent
- Generates SQL
- Executes it on a real database
- Returns actual results

This simulates real-world data tools used by analysts and engineers.

---

## ⚙️ Tech Stack

- Python
- FastAPI
- OpenAI API
- SQLite
- HTML + CSS + JavaScript

---

## 📂 Project Structure


ai-sql-query-generator/
│
├── main.py
├── database.db
├── requirements.txt
├── README.md
├── .gitignore
└── venv/


---

## ⚙️ Setup & Run

### 1. Clone repo

```bash
git clone https://github.com/123Rohit123/ai-sql-query-generator.git
cd ai-sql-query-generator
2. Create virtual environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
python3 -m pip install -r requirements.txt
4. Set API key
export OPENAI_API_KEY="your_api_key"
5. Run app
python3 -m uvicorn main:app --reload

OR auto-open:

python3 -m uvicorn main:app --reload & sleep 2 && open http://127.0.0.1:8000