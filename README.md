# 🤖 AI Code Explainer

An intelligent web application that uses Groq's Llama 3.3 LLM to explain code snippets in simple, beginner-friendly language.

---

## 📋 Problem Statement

**The Problem:**  
New programmers and non-technical stakeholders often struggle to understand what a piece of code does. Reading raw code can be intimidating, especially when encountering unfamiliar syntax, functions, or logic structures.

**The Solution:**  
AI Code Explainer bridges this gap by leveraging Large Language Models (LLMs) to translate any code snippet into plain English explanations. Users can paste any code — Python, JavaScript, HTML, etc. — and receive an instant, human-readable explanation of what the code does and how it works.

**Target Users:**
- Beginner programmers learning to code
- Technical interview candidates reviewing code
- Non-technical team members reviewing pull requests
- Students studying computer science concepts

---

## ✨ Features

- 🔍 **Instant Code Explanation** – Paste any code and get an AI-generated explanation
- 🌐 **Language Agnostic** – Works with Python, JavaScript, Java, C++, HTML, and more
- 🚀 **Fast Response** – Powered by Groq's high-speed inference
- 💻 **Simple Web Interface** – Clean, user-friendly design
- 🔒 **Secure** – API keys stored securely in environment variables

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.11+** | Backend programming language |
| **Flask** | Web framework for routing and templating |
| **Groq API** | Llama 3.3 70B model for code explanation |
| **python-dotenv** | Environment variable management |
| **Git** | Version control |

---

## 📁 Project Structure

code_explainer/
├── app.py # Main Flask application
├── requirements.txt # Python dependencies
├── .env # API keys (not committed)
├── .gitignore # Files excluded from git
└── README.md # Project documentation
## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- Groq API key ([Get one here](https://console.groq.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Anu01-tech/code_explainer.git
   cd code_explainer
   Create and activate virtual environment

bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
Install dependencies

bash
pip install -r requirements.txt
Set up environment variables

Create a .env file in the root directory

Add your Groq API key:

text
GROQ_API_KEY=your_groq_api_key_here
Run the application

bash
python app.py
Open your browser and navigate to http://localhost:5000




