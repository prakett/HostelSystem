# 🚀 Quick Start Guide

## Option 1: Automatic Startup (Recommended for Windows)

### Method A: Using Batch File (Easiest)
1. **Double-click** `run_app.bat` in the project folder
2. This will automatically:
   - Start Ollama server
   - Load the dolphin-llama3 model
   - Launch the Flask app
3. Access the app at: **http://localhost:5000**

### Method B: Using Python Directly
```bash
python app.py
```
This will automatically start Ollama and the Flask app in one command.

---

## Option 2: Manual Startup (If you prefer separate terminals)

### Terminal 1 - Start Ollama Server:
```bash
ollama serve
```

### Terminal 2 - Load Model:
```bash
ollama run dolphin-llama3
```

### Terminal 3 - Start Flask App:
```bash
python app.py
```

---

## Prerequisites

### 1. Install Ollama
- **Download from:** https://ollama.ai
- **Or using Chocolatey (Windows):**
  ```bash
  choco install ollama
  ```

### 2. Ensure Python is installed
```bash
python --version
```

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

---

## Verification

### ✅ Check Ollama is Running
```bash
ollama list
```
Should show `dolphin-llama3` as available.

### ✅ Check Flask App
Open browser to: **http://localhost:5000**

### ✅ Test AI Chatbot
1. Login to the app
2. Go to **Hostel Bot** in navigation
3. Ask a question like "What are the hostel rules?"

---

## Troubleshooting

### Ollama Not Found
**Error:** `'ollama' is not recognized`
- **Solution:** Install Ollama and add to PATH, or restart your terminal

### Port 5000 Already in Use
**Error:** `Address already in use`
- **Solution:** Kill existing process or set different port:
  ```bash
  set PORT=5001
  python app.py
  ```

### Ollama Takes Time to Load
**Note:** First run downloads the model (~4GB), which takes time
- **Check progress:** Look at the Ollama terminal window
- **Subsequent runs:** Will be much faster

### Model Not Loaded Yet
**Error:** `⚠️ AI service is not running`
- **Solution:** Wait for the Ollama model window to finish loading
- Keep watching the Ollama model terminal for completion

---

## File Descriptions

- **`app.py`** - Main Flask app entry point (now auto-starts Ollama)
- **`run_app.bat`** - Windows batch file for easy one-click startup
- **`app/utils/ai_chatbot.py`** - AI chatbot with Ollama integration
- **`requirements.txt`** - Python dependencies

---

## 🎯 Summary

**Easiest Way:**
```
Double-click run_app.bat
→ Wait for all windows to open
→ Open http://localhost:5000
→ Start chatting with the hostel bot! 🤖
```

**Alternative Way:**
```
python app.py
→ Wait for Ollama to initialize
→ Open http://localhost:5000
→ Enjoy! 🎉
```

