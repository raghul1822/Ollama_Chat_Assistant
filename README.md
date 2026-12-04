# Ollama Chat Assistant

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

## Overview

**Ollama Chat Assistant** is a Python-based application that enables users to interact with locally hosted Large Language Models (LLMs) through the Ollama REST API.

The project demonstrates how to integrate local AI models into Python applications using HTTP-based API communication and build an interactive conversational interface with Streamlit.

It provides two ways to interact with local language models:

- **Command-Line Application:** Generate AI responses directly from the terminal using Python.
- **Web-Based Chat Application:** Interact with locally installed models through a Streamlit interface with real-time streaming responses.

The application runs language models locally through Ollama, allowing users to experiment with LLM-powered applications without depending on a cloud-based inference API.

## Features

- **Local LLM Integration:** Connects Python applications with locally hosted language models using Ollama.
- **REST API Communication:** Sends prompts and processes model responses through HTTP requests.
- **Command-Line Interaction:** Provides a simple terminal-based AI interaction experience.
- **Interactive Chat Interface:** Offers a browser-based conversational interface using Streamlit.
- **Automatic Model Discovery:** Retrieves locally installed Ollama models.
- **Model Selection:** Allows users to select an available model from the chat interface.
- **Streaming Responses:** Displays AI-generated responses incrementally.
- **Conversation History:** Maintains conversation messages within the Streamlit session.
- **API Error Handling:** Handles basic connection and API-related errors.

## Technology Stack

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
| Python | Core application development |
| Ollama | Local LLM execution and inference |
| Streamlit | Interactive web-based chat interface |
| Requests | HTTP communication with the Ollama REST API |
| uv | Python dependency and environment management |
| Git | Version control |
| GitHub | Source code hosting and collaboration |

## Project Architecture

The application follows a simple architecture that connects the user interface, Python application logic, Ollama API and locally hosted language models.

### 1. Command-Line Application

```text
+------------------+
|    User Prompt   |
+------------------+
         |
         v
+------------------+
| Python Application |
+------------------+
         |
         v
+------------------+
|  Ollama REST API |
+------------------+
         |
         v
+------------------+
|   Local LLM      |
+------------------+
         |
         v
+------------------+
| Generated Response |
+------------------+
```

### 2. Streamlit Chat Application

```text
+------------------+
|    User Message  |
+------------------+
         |
         v
+------------------+
| Streamlit UI     |
+------------------+
         |
         v
+------------------+
| Python Logic     |
+------------------+
         |
         v
+------------------+
| Ollama REST API  |
+------------------+
         |
         v
+------------------+
| Selected Local   |
| Language Model   |
+------------------+
         |
         v
+------------------+
| Streaming Response |
+------------------+
```

## Project Structure

```text
Ollama_Chat_Assistant/
│
├── assets/
│   └── screenshots/
│
├── basic.py
├── chat.py
│
├── README.md
├── LICENSE
├── .gitignore
│
├── pyproject.toml
└── uv.lock
```

| File / Directory | Description |
|---|---|
| `basic.py` | Terminal-based LLM application |
| `chat.py` | Streamlit-based conversational interface |
| `assets/screenshots/` | Application screenshots |
| `pyproject.toml` | Project metadata and dependencies |
| `uv.lock` | Locked dependency versions |
| `README.md` | Project documentation |
| `LICENSE` | MIT License |

## Prerequisites

Make sure the following tools are installed before running the application:

- Python 3.11 or higher
- [Ollama](https://ollama.com/download)
- [uv](https://docs.astral.sh/uv/)
- [Git](https://git-scm.com/)

## Installation and Setup

Follow these steps to set up and run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/raghul1822/Ollama_Chat_Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Ollama_Chat_Assistant
```

### 3. Install Project Dependencies

```bash
uv sync
```

This command creates or updates the project environment and installs the dependencies defined in the project configuration.

### 4. Verify Ollama Installation

```bash
ollama --version
```

### 5. Download a Language Model

For this project, the default model is `qwen3:4b`.

```bash
ollama pull qwen3:4b
```

### 6. Verify Installed Models

```bash
ollama list
```

**Important:** Ensure that Ollama is running and the selected model is available before launching either application.

## Running the Application

The project provides two execution modes.

### 1. Command-Line Application

Launch the terminal-based application:

```bash
uv run python basic.py
```

This application sends user prompts to the locally running Ollama service and displays the generated responses in the terminal.

### 2. Streamlit Chat Application

Launch the interactive web application:

```bash
uv run python -m streamlit run chat.py
```

After starting the application, open the following URL in your browser:

```text
http://localhost:8501
```

You can then select an installed Ollama model and start interacting with it through the chat interface.

## Model Configuration

The command-line application currently uses `qwen3:4b` as its default model.

To install another supported model, execute:

```bash
ollama pull llama3.2
```

To view all locally installed models:

```bash
ollama list
```

The Streamlit application retrieves available local models and provides model selection through its interface.

Explore additional models in the [Ollama Model Library](https://ollama.com/library).

## Screenshots

Screenshots of the application will be added here to demonstrate its interface and functionality.

### Chat Interface

<!-- Add your actual chat interface screenshot here -->

### AI-Generated Response

<!-- Add your actual AI response screenshot here -->

## Troubleshooting

### Ollama Connection Error

If the application cannot connect to Ollama, verify that the Ollama service is running.

Check the local API endpoint:

```text
http://localhost:11434
```

### Model Not Found

Check the installed models:

```bash
ollama list
```

If the required model is unavailable, download it:

```bash
ollama pull qwen3:4b
```

### Dependency Installation Issues

Synchronize the project dependencies:

```bash
uv sync
```

### Streamlit Execution Issues

Run Streamlit using the project environment:

```bash
uv run python -m streamlit run chat.py
```

## Learning Outcomes

This project provides practical experience in:

- Python application development.
- Large Language Model (LLM) integration.
- Local AI model execution using Ollama.
- REST API integration and HTTP communication.
- Streamlit application development.
- Streaming AI-generated responses.
- Python dependency and environment management.
- Basic AI application architecture.
- Building applications around locally hosted LLMs.

## Future Enhancements

The following features are planned for future development:

- Custom Ollama model and server configuration.
- Improved chat interface and user controls.
- Clear conversation and regenerate response functionality.
- Persistent conversation storage.
- Model parameter configuration.
- Enhanced logging and exception handling.
- Automated testing.
- Retrieval-Augmented Generation (RAG).
- Document-based question answering.
- Conversation export and management.

*Note: These enhancements represent planned features and are not currently implemented.*

## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for more information.

## Author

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
