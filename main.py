from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse
from openai import OpenAI
import sqlite3
import json

app = FastAPI()
client = OpenAI()


def run_query(sql):
    try:
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute(sql)
        results = cursor.fetchall()
        conn.close()
        return results
    except Exception as e:
        return str(e)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>AI SQL Generator</title>
<style>
body { font-family: Arial; background:#f4f6f8; padding:40px; }
.container { max-width:900px; margin:auto; background:white; padding:30px; border-radius:16px; }
textarea, select, button { width:100%; padding:12px; margin-top:12px; }
button { background:black; color:white; cursor:pointer; }
code { display:block; background:#111; color:#0f0; padding:12px; margin-top:10px; }
</style>
</head>
<body>
<div class="container">
<h1>AI SQL Query Generator</h1>

<textarea id="schema" rows="4">customers(id, name, email), orders(id, customer_id, amount, created_at)</textarea>

<textarea id="request" rows="3" placeholder="Ask in plain English"></textarea>

<button onclick="generate()">Generate SQL</button>

<div id="result"></div>
</div>

<script>
async function generate() {
    const formData = new FormData();
    formData.append("schema", document.getElementById("schema").value);
    formData.append("request", document.getElementById("request").value);

    const res = await fetch("/generate", { method:"POST", body:formData });
    const data = await res.json();

    document.getElementById("result").innerHTML = `
        <h3>SQL</h3>
        <code>${data.sql_query}</code>

        <h3>Explanation</h3>
        <p>${data.explanation}</p>

        <h3>Result</h3>
        <pre>${JSON.stringify(data.result, null, 2)}</pre>
    `;
}
</script>
</body>
</html>
"""


@app.post("/generate")
def generate(schema: str = Form(...), request: str = Form(...)):

    prompt = f"""
Generate SQL query.

Schema:
{schema}

Request:
{request}

Return JSON:
{{
  "sql_query": "...",
  "explanation": "..."
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    content = response.choices[0].message.content.strip()
    content = content.replace("```json","").replace("```","").strip()

    result = json.loads(content)

    query_result = run_query(result["sql_query"])

    return JSONResponse({
        "sql_query": result["sql_query"],
        "explanation": result["explanation"],
        "result": query_result
    })