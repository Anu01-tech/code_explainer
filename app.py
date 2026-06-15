from flask import Flask, request, render_template_string
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Code Explainer</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; padding: 20px; }
        textarea { width: 100%; height: 200px; font-family: monospace; }
        button { background: #4CAF50; color: white; padding: 10px; margin: 10px 0; cursor: pointer; }
        .output { background: #f4f4f4; padding: 15px; border-radius: 5px; margin-top: 20px; }
    </style>
</head>
<body>
    <h1>🤖 AI Code Explainer</h1>
    <p><em>Paste any code, and AI will explain it in simple terms</em></p>
    
    <form method="POST">
        <textarea name="code" placeholder="Paste your code here...">{{ code or '' }}</textarea>
        <br>
        <button type="submit">Explain Code</button>
    </form>
    
    {% if explanation %}
    <div class="output">
        <h3>📝 Explanation:</h3>
        <p>{{ explanation }}</p>
    </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    code = ""
    explanation = ""
    
    if request.method == "POST":
        code = request.form["code"]
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{
                "role": "user", 
                "content": f"Explain this code in simple terms for a beginner:\n\n{code}"
            }]
        )
        explanation = response.choices[0].message.content
    
    return render_template_string(html, code=code, explanation=explanation)

if __name__ == "__main__":
    app.run(debug=True)