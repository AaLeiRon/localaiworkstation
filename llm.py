
from langchain_ollama import OllamaLLM
from model_manager import ensure_model_running

def load_llm(model):

    ensure_model_running(model)

    return OllamaLLM(model=model)
