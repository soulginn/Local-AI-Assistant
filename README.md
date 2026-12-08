# Local AI Coding Assistant

A locally running AI coding assistant built using **Ollama**, **Qwen 3.5 4B**, and **Gradio**.

The application allows users to enter programming requests and receive AI-generated Python code and explanations through a simple web interface.

## Features

- Runs locally using Ollama.
- Uses Qwen 3.5 4B as the language model.
- Generates Python code based on user prompts.
- Provides explanations alongside generated solutions.
- Includes a simple Gradio-based user interface.
- Does not require paid cloud AI APIs.

## Technologies Used

- Python
- Ollama
- Qwen 3.5 4B
- Gradio
- Requests

## Project Structure

```text
Local-AI-Assistant/
│
├── app/
│   └── main.py
│
├── test.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- Ollama
- Qwen 3.5 4B model

## Installation and Setup

### 1. Install Ollama

Download Ollama from:

https://ollama.com/

### 2. Download the model

Open a terminal and run:

```bash
ollama pull qwen3.5:4b
```

### 3. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Local-AI-Assistant
```

### 4. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

Make sure Ollama is running, then execute:

```bash
python app/main.py
```

Open the local interface:

http://127.0.0.1:7860

## How It Works

1. The user enters a programming request through the Gradio interface.
2. The Python backend receives the prompt.
3. The application sends an HTTP request to Ollama's local API.
4. Ollama processes the request using Qwen 3.5 4B.
5. The generated response is returned to the application.
6. Gradio displays the generated code and explanation.

## Note

The language model runs locally through Ollama. The application does not send prompts to a paid cloud AI API.