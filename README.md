## Ollama Chat Assistant

<p align="center">
  A Local AI Chat Application Built with Python, Ollama and Streamlit
</p>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  </a>
  <a href="https://ollama.com/">
    <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama"/>
  </a>
  <a href="https://streamlit.io/">
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
  </a>
  <a href="https://docs.astral.sh/uv/">
    <img src="https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=astral&logoColor=white" alt="uv"/>
  </a>
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License"/>
</p>

---

### Overview

Ollama Chat Assistant is a Python-based application that integrates locally hosted Large Language Models (LLMs) through the Ollama REST API.

It provides two ways to interact with local AI models:

- **Basic Python Application:** Send prompts and receive AI-generated responses through the terminal.
- **Streamlit Chat Application:** Interact with installed Ollama models through a browser-based chat interface with streaming responses.

### Features

- Local LLM integration using Ollama.
- Python-based REST API communication.
- Terminal-based text generation.
- Interactive Streamlit chat interface.
- Automatic retrieval of locally installed models.
- Model selection through the chat interface.
- Streaming AI-generated responses.
- Session-based conversation history.
- Basic API error handling.

### Technology Stack

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://skillicons.dev/icons?i=python" height="48" alt="Python"/>
  </a>
  <a href="https://ollama.com/">
    <img src="https://cdn.simpleicons.org/ollama/FFFFFF" height="48" alt="Ollama"/>
  </a>
  <a href="https://streamlit.io/">
    <img src="https://cdn.simpleicons.org/streamlit/FF4B4B" height="48" alt="Streamlit"/>
  </a>
  <a href="https://git-scm.com/">
    <img src="https://skillicons.dev/icons?i=git" height="48" alt="Git"/>
  </a>
  <a href="https://github.com/">
    <img src="https://skillicons.dev/icons?i=github" height="48" alt="GitHub"/>
  </a>
</p>

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local LLM execution |
| Streamlit | Web-based chat interface |
| Requests | HTTP API communication |
| uv | Dependency and environment management |
| Git & GitHub | Version control |

### Project Structure

```text
Ollama_Chat_Assistant/
│
├── basic.py
├── chat.py
│
├── assets/
│   └── screenshots/
│
├── README.md
├── LICENSE
├── .gitignore
├── pyproject.toml
└── uv.lock
```

### Prerequisites

- Python 3.11 or higher
- [Ollama](https://ollama.com/download)
- [uv](https://docs.astral.sh/uv/)
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/raghul1822/Ollama_Chat_Assistant.git
```

**2. Navigate to the project directory**

```bash
cd Ollama_Chat_Assistant
```

**3. Install dependencies**

```bash
uv sync
```

**4. Verify Ollama installation**

```bash
ollama --version
```

**5. Download a language model**

```bash
ollama pull qwen3:4b
```

Verify installed models:

```bash
ollama list
```

Make sure Ollama is running before launching the applications.

### Usage

#### Basic Python Application

Run the terminal-based application:

```bash
uv run python basic.py
```

**Architecture**

```text
User Prompt
     |
     v
Python Application
     |
     v
Ollama REST API
     |
     v
Local Language Model
     |
     v
Generated Response
```

#### Streamlit Chat Application

Run the web-based chatbot:

```bash
uv run python -m streamlit run chat.py
```

Open the local URL:

```text
http://localhost:8501
```

**Architecture**

```text
User Message
     |
     v
Streamlit Interface
     |
     v
Python Application
     |
     v
Ollama REST API
     |
     v
Selected Local Model
     |
     v
Streaming Response
```

### Screenshots

#### Chat Interface

<!-- Add your actual screenshot here -->

#### AI Response

<!-- Add your actual screenshot here -->

### Configuration

The basic application currently uses `qwen3:4b` as its default model.

To install another model:

```bash
ollama pull llama3.2
```

The Streamlit application retrieves available local models for selection.

Explore additional models in the [Ollama Model Library](https://ollama.com/library).

### Troubleshooting

**Ollama connection error**

Verify that Ollama is running and its local API is accessible:

```text
http://localhost:11434
```

**Model not found**

```bash
ollama list
ollama pull qwen3:4b
```

**Dependency issues**

```bash
uv sync
```

**Streamlit execution issues**

```bash
uv run python -m streamlit run chat.py
```

### Learning Objectives

- Python application development
- REST API integration
- Local Large Language Models
- Ollama API communication
- Streamlit application development
- Streaming AI responses
- Python dependency management
- Basic AI application architecture

### Future Improvements

- Custom model and server configuration
- Improved chat interface and controls
- Clear chat and regenerate response
- Persistent conversation history
- Model parameter configuration
- Improved logging and error handling
- Automated testing
- Retrieval-Augmented Generation (RAG)
- Document-based question answering

*These are planned improvements and are not currently implemented features.*

### License

Distributed under the MIT License. See [LICENSE](LICENSE) for more information.

### Author

**Raghul A.**

Aspiring AI Engineer | Python Developer

<p>
  <a href="https://github.com/raghul1822">
    <img src="https://img.shields.io/badge/GitHub-raghul1822-181717?style=flat-square&logo=github" alt="GitHub"/>
  </a>
  <a href="https://linkedin.com/in/raghul-ai">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin" alt="LinkedIn"/>
  </a>
  <a href="mailto:raghul202202@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/>
  </a>
</p>

---

<p align="center">
  Built with Python, Ollama and Streamlit.
</p>