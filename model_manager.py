
import subprocess, psutil, time
from config import MAX_MODELS_RUNNING

running_models = []

def count_ollama_processes():
    count = 0
    for p in psutil.process_iter(['name','cmdline']):
        try:
            if "ollama" in " ".join(p.info['cmdline']).lower():
                count += 1
        except:
            pass
    return count

def ensure_model_running(model):

    global running_models

    if model in running_models:
        return

    while count_ollama_processes() >= MAX_MODELS_RUNNING:
        time.sleep(2)

    subprocess.Popen(["ollama","run",model])

    running_models.append(model)
