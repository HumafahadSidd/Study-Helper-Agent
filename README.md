# 📚 StudyHelperAgent

An AI-powered **study assistant agent** built with Python, OpenAI Agents SDK, and Google Gemini. StudyHelperAgent is designed to help students understand academic concepts, get study guidance, answer questions, and summarize educational content.

> 🚧 **Project Status:** Prototype / Learning Project

---

## ✨ Features

* 🤖 AI-powered study assistance
* 📖 Subject-specific study tips
* ❓ Academic question support
* 📝 Educational passage summarization
* 🎓 Student-friendly explanations
* 🧠 Step-by-step learning guidance
* 🔧 Tool-based AI agent architecture
* 🔐 Secure API key management with environment variables
* ⚡ Python-based lightweight implementation

---

## 🛠️ Tech Stack

| Technology           | Purpose                           |
| -------------------- | --------------------------------- |
| 🐍 Python 3.12+      | Core programming language         |
| 🤖 OpenAI Agents SDK | Agent and tool architecture       |
| ✨ Google Gemini      | AI language model                 |
| 🔑 python-dotenv     | Environment variable management   |
| ⚡ uv                 | Dependency and project management |

---

## 🏗️ Architecture

The project follows a simple agent-and-tools architecture:

```text
                         ┌──────────────────┐
                         │     Student      │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ StudyHelperAgent │
                         └────────┬─────────┘
                                  │
                 ┌────────────────┼────────────────┐
                 │                │                │
                 ▼                ▼                ▼
        ┌────────────────┐ ┌───────────────┐ ┌─────────────────┐
        │ Study Tips     │ │ Study Helper  │ │ Summarization   │
        │ Tool           │ │ Tool          │ │ Tool            │
        └────────────────┘ └───────────────┘ └─────────────────┘
                 │                │                │
                 └────────────────┼────────────────┘
                                  ▼
                         ┌──────────────────┐
                         │   Gemini Model   │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ Student-Friendly │
                         │     Response     │
                         └──────────────────┘
```

The agent receives a student's request and can use its available tools to provide appropriate academic assistance.

---

## 📁 Project Structure

```text
StudyHelperAgent/
│
├── main.py              # Main agent and tool implementation
├── pyproject.toml       # Project configuration and dependencies
├── uv.lock              # Locked dependency versions
├── README.md            # Project documentation
├── .env                 # API credentials (not committed)
└── .gitignore           # Ignored files and secrets
```

---

## 🧩 Available Tools

### 1. 📖 `get_study_tips()`

Provides study strategies based on the selected subject.

Example:

```text
Subject: Mathematics

Tips:
- Practice problems regularly.
- Review important formulas.
- Solve previous questions.
- Identify weak topics and revise them.
```

---

### 2. ❓ `study_helper()`

Provides academic assistance using different modes.

#### Supported Modes

* `tips` — Provides study strategies
* `question` — Provides help with academic questions

Example:

```text
Question:
What is the Pythagorean theorem?

Answer:
In a right-angled triangle:

a² + b² = c²

where c is the hypotenuse.
```

---

### 3. 📝 `summarize_passage()`

Summarizes educational passages into a shorter and easier-to-understand form.

Example:

```text
Input:
Photosynthesis is the process by which green plants
prepare their food using sunlight...

Output:
Photosynthesis is the process through which green plants
make food using sunlight, carbon dioxide, and water.
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd StudyHelperAgent
```

### 2. Create a Virtual Environment

Using Python:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

Using `uv`:

```bash
uv sync
```

Or using pip:

```bash
pip install -e .
```

---

## 🔐 Environment Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

### ⚠️ Security

Never commit your API key to GitHub.

Make sure `.env` is included in `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

---

## ▶️ Running the Agent

Run the application with Python:

```bash
python main.py
```

Or with `uv`:

```bash
uv run python main.py
```

---

## 💡 Example Use Cases

StudyHelperAgent can assist students with:

* 📐 Mathematics
* 🔬 Science
* ⚛️ Chemistry
* 🧬 Biology
* ⚡ Physics
* 📚 English
* 📝 Exam preparation
* 🧠 Concept explanations
* 📖 Study planning
* 🔄 Revision
* 📄 Educational summaries

### Example Questions

```text
Explain photosynthesis in simple words.

What is the Pythagorean theorem?

Give me study tips for Mathematics.

Summarize this passage.

Explain acceleration for a Class 9 student.

Help me prepare for my science exam.
```

---

## 🧠 Current Implementation

The current version demonstrates the fundamentals of an AI agent with tool integration.

The project currently includes:

* Agent configuration
* Gemini model integration
* Tool definitions
* Tool calling architecture
* Academic assistance
* Passage summarization
* Environment-based API configuration

Some tool responses are currently **predefined/hardcoded** for demonstration purposes.

This makes the current version suitable as a learning prototype for understanding agent architecture and tool calling.

---

## 🚧 Current Limitations

The current prototype has several limitations:

* Some tool responses are hardcoded.
* Limited subject coverage.
* No persistent student memory.
* No database integration.
* No streaming responses.
* Limited error handling.
* No web interface.
* No student progress tracking.
* No dynamic quiz generation.
* No document/PDF knowledge base.

---

## 🚀 Future Roadmap

The project can be expanded into a complete AI learning platform.

### Phase 1 — Core Improvements

* [ ] Dynamic AI-powered question answering
* [ ] Better tool validation
* [ ] Improved error handling
* [ ] More academic subjects
* [ ] Grade-level personalization

### Phase 2 — Learning Features

* [ ] 📝 Quiz generation
* [ ] 🎯 Practice mode
* [ ] 📚 Exam preparation mode
* [ ] 🔄 Revision mode
* [ ] 📊 Student progress tracking
* [ ] 🧠 Personalized learning recommendations

### Phase 3 — Memory & Knowledge

* [ ] Conversation memory
* [ ] Student profiles
* [ ] Learning history
* [ ] PDF/document support
* [ ] RAG-based study material search
* [ ] Vector database integration

### Phase 4 — Production

* [ ] FastAPI backend
* [ ] Modern web interface
* [ ] Authentication
* [ ] Database integration
* [ ] Streaming responses
* [ ] Deployment
* [ ] Automated testing

---

## 🎯 Project Goal

The goal of **StudyHelperAgent** is to build a reliable AI learning companion that helps students:

> **Understand → Practice → Revise → Improve**

Instead of simply giving answers, the long-term goal is to help students understand concepts through clear explanations, examples, practice questions, and personalized learning support.

---

## 📚 Learning Objectives

This project is also a practical learning project for exploring:

* Python
* AI Agents
* Agentic AI
* Tool Calling
* LLM Integration
* Google Gemini
* OpenAI Agents SDK
* Prompt Engineering
* Environment Configuration
* AI-powered Education

---

## 📌 Project Status

**Current Version:** Prototype 🚧

The project currently demonstrates the basic architecture of an AI study agent and its tool-calling workflow.

The next major step is to replace predefined responses with fully dynamic AI-powered tools and introduce personalized student learning features.

---

## 👩‍💻 Author

**Huma**

Student & AI/Software Development Learner

### Areas of Exploration

* 🤖 Artificial Intelligence
* 🧠 AI Agents
* 🐍 Python
* ✨ Generative AI
* 🔧 Tool Calling
* 📚 AI-powered Education

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

**Built with Python + AI Agents + Gemini 🚀**
