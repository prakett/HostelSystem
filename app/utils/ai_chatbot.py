import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Ollama configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "dolphin-llama3")

SYSTEM_PROMPT = """
You are an AI assistant for Jakarta Hostel Management System.
Only answer hostel-related questions such as:
- hostel rules
- mess timings
- issue reporting
- complaint status
- warden and hostel info

Be polite, short, and helpful.
"""

def check_ollama_health():
    """Check if Ollama is running and responding"""
    try:
        response = requests.get(
            f"{OLLAMA_BASE_URL}/api/tags",
            timeout=2
        )
        return response.status_code == 200
    except:
        return False

def get_ai_reply(user_message: str) -> str:
    """
    Sends the user message to Ollama (local Llama model) and returns the AI's response.
    If the API fails, returns a friendly error message.
    
    Make sure ollama is running locally with:
    - cmd /k "ollama serve"
    - cmd /k "ollama run dolphin-llama3"
    """
    
    # First check if Ollama is reachable
    if not check_ollama_health():
        return """❌ OLLAMA NOT RUNNING

The AI chatbot requires Ollama to be running.

To start Ollama, open TWO command terminals:

Terminal 1 (Server):
  cmd /k "ollama serve"

Terminal 2 (Model):
  cmd /k "ollama run dolphin-llama3"

Then try asking again!"""
    
    try:
        headers = {
            "Content-Type": "application/json"
        }

        payload = {
            "model": OLLAMA_MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7,
            "stream": False
        }

        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            headers=headers,
            json=payload,
            timeout=60  # Increased timeout for slow responses
        )
        
        # Debug logging
        print(f"[CHATBOT] Ollama Status: {response.status_code}")
        print(f"[CHATBOT] Response Preview: {response.text[:100]}")
        
        response.raise_for_status()
        data = response.json()
        
        if "message" in data and "content" in data["message"]:
            reply = data["message"]["content"].strip()
            # Ensure we return a non-empty string
            return reply if reply else "I'm thinking... Please try again."
        else:
            print(f"[CHATBOT] Unexpected response format: {data}")
            return "I received a response but couldn't understand it. Please try again."
            
    except requests.exceptions.ConnectionError as e:
        return f"""❌ CANNOT CONNECT TO OLLAMA

Error: {str(e)}

Make sure Ollama is running:
1. Open Terminal 1: cmd /k "ollama serve"
2. Open Terminal 2: cmd /k "ollama run dolphin-llama3"
3. Then try again"""
        
    except requests.exceptions.Timeout:
        return "⏳ Ollama is taking too long to respond. It might be busy loading the model. Please wait a moment and try again."
        
    except requests.exceptions.RequestException as e:
        return f"❌ Ollama error: {str(e)}\n\nMake sure Ollama is running."
        
    except KeyError as e:
        print(f"[CHATBOT] KeyError: {e}")
        return "❌ Ollama returned an unexpected response format. Please try again."
        
    except Exception as e:
        print(f"[CHATBOT] Exception: {type(e).__name__}: {str(e)}")
        return f"❌ Unexpected error: {str(e)}"
