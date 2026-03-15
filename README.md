
# Local AI Workstation v2

A powerful local AI system designed for multi-model environments with Ollama.

Features
- ChatGPT-like UI
- Model selector
- Automatic model start via `ollama run`
- Max running models limiter (default: 3)
- Tool system
- Image generation support
- RAG document search
- Streaming responses
- Multi-model routing option

Works with your installed models such as:
qwen3
qwen3-coder
deepseek-r1
gpt-oss
gemma3

Run:
pip install -r requirements.txt
streamlit run app.py
