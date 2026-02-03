# Ollama Chatbot

A simple and elegant Streamlit chatbot application that uses locally running Ollama models.

## Prerequisites

1. **Install Ollama**: Download and install from [ollama.ai](https://ollama.ai)
2. **Pull a model**: Run `ollama pull llama2` (or any other model)

## Setup Instructions

### 1. Create Virtual Environment

```bash
# Navigate to project directory
cd c:\Users\codanics.TUFAIL\Documents\llms_apps\02_ollama_based_chatbot

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app.py
```

## Features

- 🤖 Chat with local Ollama models
- 🔄 Switch between different models
- 💬 Persistent chat history
- 🎨 Clean and intuitive interface
- ⚡ Streaming responses

## Usage

1. Ensure Ollama is running on your system
2. Launch the app with `streamlit run app.py`
3. Select your preferred model from the sidebar
4. Start chatting!

## Available Models

Pull models using:
```bash
ollama pull llama2
ollama pull mistral
ollama pull codellama
```

View all available models: [Ollama Library](https://ollama.ai/library)
