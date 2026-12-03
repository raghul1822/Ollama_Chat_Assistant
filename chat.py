
import streamlit as st
import requests
import json

OLLAMA_BASE_URL = "http://localhost:11434"


# Fetch available Ollama models
def get_ollama_models_list():
    try:
        response = requests.get(
            f"{OLLAMA_BASE_URL}/api/tags",
            timeout=10
        )
        response.raise_for_status()

        models_data = response.json()

        return [
            model["name"]
            for model in models_data.get("models", [])
        ]

    except requests.exceptions.RequestException as e:
        st.error(f"Could not fetch Ollama models: {e}")
        return []


# Generate streaming response
def get_ollama_response_stream(prompt, model_name):
    url = f"{OLLAMA_BASE_URL}/api/generate"

    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": True
    }

    try:
        with requests.post(
            url,
            json=payload,
            stream=True,
            timeout=(10, 300)
        ) as response:

            response.raise_for_status()

            for line in response.iter_lines():
                if line:
                    data = json.loads(line.decode("utf-8"))

                    chunk = data.get("response", "")

                    if chunk:
                        yield chunk

                    if data.get("error"):
                        yield f"\nError: {data['error']}"
                        break

                    if data.get("done"):
                        break

    except requests.exceptions.RequestException as e:
        yield f"Error during Ollama request: {e}"

    except json.JSONDecodeError as e:
        yield f"Invalid JSON response: {e}"


# Streamlit configuration
st.set_page_config(
    page_title="Ollama Chat App",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Ollama Chat Assistant")
st.divider()


# Sidebar
with st.sidebar:
    st.header("Model Settings")

    available_models = get_ollama_models_list()

    if available_models:

        default_model = (
            "qwen3:4b"
            if "qwen3:4b" in available_models
            else available_models[0]
        )

        selected_model = st.selectbox(
            "Choose an Ollama Model:",
            options=available_models,
            index=available_models.index(default_model)
        )

        st.success(f"Using: {selected_model}")

    else:
        st.error("No Ollama models available.")
        st.stop()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! How can I help you today? 👋"
        }
    ]


# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
if prompt := st.chat_input("Ask something..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        full_response = st.write_stream(
            get_ollama_response_stream(
                prompt,
                selected_model
            )
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })
