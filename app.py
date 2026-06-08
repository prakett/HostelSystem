import os
import sys
import subprocess
import time
import requests
from app import create_app
from dotenv import load_dotenv

load_dotenv()

def check_ollama_running(url="http://localhost:11434"):
    """Check if Ollama server is running"""
    try:
        response = requests.get(f"{url}/api/tags", timeout=2)
        return response.status_code == 200
    except:
        return False

def start_ollama_services():
    """Start Ollama server and load the dolphin-llama3 model"""
    print("\n" + "="*60)
    print("[INFO] Starting Ollama AI Services...")
    print("="*60 + "\n")
    
    # Check if already running
    if check_ollama_running():
        print("[OK] Ollama server is already running!")
        return
    
    try:
        # Start ollama serve in background
        print("[INFO] Starting Ollama server...")
        ollama_process = subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        )
        print("[OK] Ollama server started (PID: {})".format(ollama_process.pid))

        # Wait for server to be ready
        print("[INFO] Waiting for Ollama server to initialize...")
        time.sleep(3)
        
        # Check if server is ready
        max_retries = 15
        for i in range(max_retries):
            if check_ollama_running():
                print("[OK] Ollama server is ready!")
                break
            time.sleep(1)
            print("[...] Trying... ({}/{})".format(i+1, max_retries))
        else:
            print("[WARN] Ollama server startup timed out, but continuing anyway...")

        # Load the model in background
        print("[INFO] Loading dolphin-llama3 model...")
        model_process = subprocess.Popen(
            ["ollama", "run", "dolphin-llama3"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        )
        print("[OK] Model loading started (PID: {})".format(model_process.pid))
        print("[...] (This may take a moment on first run...)\n")

        print("="*60)
        print("[OK] AI Services are ready!")
        print("="*60 + "\n")
        
    except FileNotFoundError:
        print("[WARN] WARNING: Ollama is not installed or not in PATH!")
        print("[WARN]    Please install Ollama from: https://ollama.ai")
        print("[WARN]    Or install it via: choco install ollama")
        print("[WARN]    Continuing without AI chatbot support...\n")
    except Exception as e:
        print("[ERROR] Error starting Ollama: {}".format(str(e)))
        print("[WARN]    Continuing without AI chatbot support...\n")

app = create_app()

if __name__ == "__main__":
    # Start Ollama services
    start_ollama_services()
    
    port = int(os.environ.get("PORT", 5000))
    print("[INFO] Starting Flask app on http://0.0.0.0:{}\n".format(port))
    app.run(host="0.0.0.0", port=port)




