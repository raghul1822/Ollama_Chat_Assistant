# Ollama Chat Assistant

A local AI chatbot built with **Python, Ollama, and Streamlit**. Interact with locally running Large Language Models (LLMs) through a simple Python application or an interactive web-based chat interface.

## Overview

Ollama Chat Assistant is a beginner-friendly project that demonstrates how to integrate locally hosted Large Language Models into Python applications using the Ollama REST API.

The project provides two ways to interact with AI models:

- **Basic Python Application:** Send prompts to an Ollama model and receive generated responses through the terminal.
- **Streamlit Chat Application:** Interact with locally installed Ollama models through a browser-based chat interface with streaming responses.

The main goal is to understand local LLM integration, API communication, Python development, and building AI-powered applications.

## Features

- Run Large Language Models locally using Ollama.
- Connect Python applications with the Ollama REST API.
- Generate AI responses from user prompts.
- Interactive Streamlit chat interface.
- Retrieve available locally installed Ollama models.
- Select an available model from the interface.
- Stream AI-generated responses.
- Maintain conversation history during the active Streamlit session.
- Basic API connection and request error handling.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local Large Language Models |
| Streamlit | Interactive web interface |
| Requests | HTTP API communication |
| uv | Python dependency and environment management |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
Ollama_Chat_Assistant/
│
├── basic.py                  # Basic terminal-based AI application
├── chat.py                   # Streamlit chatbot application
│
├── assets/
│   └── screenshots/          # Application screenshots
│
├── README.md                 # Project documentation
├── LICENSE                   # MIT License
├── .gitignore                # Git ignored files
├── pyproject.toml             # Project configuration
└── uv.lock                    # Locked dependencies
```

## Prerequisites

Install the following before running this project:

- Python 3.11 or higher
- [Ollama](https://ollama.com/download)
- [uv](https://docs.astral.sh/uv/)
- Git (optional, for cloning the repository)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/raghul1822/Ollama_Chat_Assistant.git
```

### 2. Navigate to the Project

```bash
cd Ollama_Chat_Assistant
```

### 3. Install Dependencies

Use uv to install the project dependencies:

```bash
uv sync
```

This creates the project virtual environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

### 4. Install and Start Ollama

Download and install Ollama:

https://ollama.com/download

Verify the installation:

```bash
ollama --version
```

Check the available local models:

```bash
ollama list
```

### 5. Download an AI Model

If you don't already have a model installed, download Qwen3 4B:

```bash
ollama pull qwen3:4b
```

Make sure Ollama is running before launching either application.

## Running the Applications

### 1. Basic Python Application

The `basic.py` script demonstrates how to send a prompt to an Ollama model through the REST API and display its response.

Run:

```bash
uv run python basic.py
```

**Workflow:**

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
Generated AI Response
    |
    v
Terminal Output
```

### 2. Streamlit Chat Application

The `chat.py` script provides a browser-based chat interface for interacting with locally installed Ollama models.

Run:

```bash
uv run python -m streamlit run chat.py
```

After starting the application, open the local URL displayed in your terminal. Streamlit normally provides:

```text
http://localhost:8501
```

**Workflow:**

```text
User Message
    |
    v
Streamlit Chat Interface
    |
    v
Python Application
    |
    v
Ollama REST API
    |
    v
Selected Local LLM
    |
    v
Streaming AI Response
    |
    v
Chat Interface
```

## Configuration

The basic application currently uses `qwen3:4b` as its default model.

For the Streamlit application, available models are retrieved from the local Ollama installation.

To use another model:

1. Find an available model at https://ollama.com/library.
2. Download it using `ollama pull MODEL_NAME`.
3. Select it in the application if it appears in the available model list.

Example:

```bash
ollama pull llama3.2
```

## Troubleshooting

### 1. Cannot Connect to Ollama

**Problem:** Python cannot communicate with the Ollama server.

**Solution:**

- Make sure Ollama is installed.
- Make sure Ollama is running.
- Verify the local API endpoint:

```text
http://localhost:11434
```

### 2. Model Not Found

**Problem:** The requested model is not installed.

**Solution:**

```bash
ollama list
```

Download the required model:

```bash
ollama pull qwen3:4b
```

### 3. Dependency Installation Issues

**Problem:** Required Python packages are missing.

**Solution:**

```bash
uv sync
```

### 4. Streamlit Execution Issues

Run Streamlit through Python:

```bash
uv run python -m streamlit run chat.py
```

## Learning Objectives

This project provides practical experience with:

- Python application development.
- REST API integration.
- HTTP requests and JSON responses.
- Local Large Language Models.
- Ollama API integration.
- Streamlit application development.
- AI response generation.
- Streaming responses.
- Basic AI application architecture.
- Python project and dependency management.

## Future Improvements

Potential enhancements planned for future versions:

- Custom model configuration.
- Configurable Ollama server URL.
- Improved chat interface and controls.
- Clear chat and regenerate response functionality.
- Conversation export and persistent history.
- Model parameter configuration.
- Improved logging and error handling.
- Automated testing.
- Retrieval-Augmented Generation (RAG).
- Document-based question answering.

*Note: These are planned improvements and are not represented as currently implemented features.*

## License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

## Author

**Raghul A.**

Aspiring AI Engineer | Python Developer

- GitHub: https://github.com/raghul1822
- LinkedIn: https://linkedin.com/in/raghul-ai
- Email: raghul202202@gmail.com

---

If you find this project useful, consider giving it a ⭐ on GitHub!

**Built with Python, Ollama, and Streamlit.**