# 🤖 AI Code Explainer

An AI-powered web application that explains code snippets in simple, beginner-friendly language using Large Language Models (LLMs).

## 📋 Problem Statement

**The Problem**

New programmers and non-technical stakeholders often struggle to understand what a piece of code does. Reading raw code can be intimidating, especially when encountering unfamiliar syntax, functions, or programming concepts.

**The Solution**

AI Code Explainer bridges this gap by using Large Language Models to translate code into clear, human-readable explanations.

Users can paste code snippets from different programming languages and receive explanations covering what the code does, how it works, potential errors, and important programming concepts.

### 🎯 Target Users

- Beginner programmers learning to code
- Technical interview candidates reviewing code
- Students studying computer science concepts
- Developers who want to understand unfamiliar code

## ✨ Features

- 🔍 **Instant Code Explanation** – Get AI-generated explanations of submitted code.
- 🌐 **Multi-language Support** – Analyze code written in Python, JavaScript, Java, C++, and other languages.
- 📖 **Step-by-step Explanation** – Understand the logic behind each section of code.
- 🐛 **Error Identification** – Identify potential syntax, logical, and runtime errors.
- 💡 **Beginner-friendly Learning** – Understand programming concepts through simple explanations and examples.
- 🚀 **Fast AI Responses** – Powered by Groq inference.
- 🔒 **API Key Protection** – Uses environment variables to keep API credentials out of source code.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Groq API | AI-powered code analysis |
| Python-dotenv | Environment variable management |
| Markdown | Formatting AI-generated explanations |
| Bleach | HTML sanitization |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
code_explainer/
│
├── app.py
├── requirements.txt
├── .env                 # Local API credentials (not committed)
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- A Groq API key ([Get one here](https://console.groq.com/))
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Anu01-tech/code_explainer.git
cd code_explainer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root project directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

**Note:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Navigate to:

http://localhost:5000

## 🔐 Security

- API credentials are managed through environment variables.
- User-submitted code is analyzed as text and is not executed by the application.
- AI-generated HTML is sanitized before being displayed.

## 🚧 Future Improvements

- Deploy the application to a cloud platform.
- Improve explanation accuracy across programming languages.
- Add more interactive learning features.
- Enhance the user interface and user experience.





## 👩‍💻 Author

**Anugraha PJ**

B.Tech – Computer Science and Engineering (Artificial Intelligence & Machine Learning)

[GitHub](https://github.com/Anu01-tech) | [LinkedIn](https://www.linkedin.com/in/anugraha-p-j/)
