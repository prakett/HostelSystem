# 📋 Complete Setup & Auto-Launch Documentation

## What Changed?

The application now **automatically starts Ollama and the AI model** when you run `app.py` or use `run_app.bat`.

---

## 🎯 How to Run the Application

### Option 1: One-Click Launch (Easiest for Windows)
**File:** `run_app.bat` (in project root)

1. **Double-click** `run_app.bat`
2. **Three command windows will open:**
   - ✅ Ollama server window
   - ✅ Model loader window  
   - ✅ Flask app window
3. **Wait** for all services to initialize (~30-60 seconds on first run)
4. **Open browser:** `http://localhost:5000`

---

### Option 2: Python Direct Launch (Any OS)
```bash
python app.py
```

**What happens:**
- ✅ Checks if Ollama is already running
- ✅ Starts Ollama server (if not running)
- ✅ Loads dolphin-llama3 model
- ✅ Starts Flask application
- ✅ Shows status messages in terminal

---

### Option 3: Manual Launch (If you prefer control)
**Terminal 1:**
```bash
ollama serve
```

**Terminal 2:**
```bash
ollama run dolphin-llama3
```

**Terminal 3:**
```bash
python app.py
```

---

## 📁 Files Added/Modified

### Modified Files:
- **`app.py`** - Enhanced with auto-launch Ollama function
  - New: `check_ollama_running()` - Checks if Ollama is active
  - New: `start_ollama_services()` - Auto-starts Ollama + model
  - Enhanced: Main entry point now calls startup function

- **`app/utils/ai_chatbot.py`** - Upgraded to use local Ollama
  - Uses: `http://localhost:11434/api/chat`
  - Model: `dolphin-llama3`
  - Graceful error handling

- **`app/templates/hostel/chatbot.html`** - Updated UI
  - Shows Ollama startup instructions
  - Powered by message added

- **`app/templates/base.html`** - Hindi text removed
  - Now shows: "JAKARTA HOSTEL MANAGEMENT SYSTEM"

- **`app/templates/publics/hostel_wardens.html`** - Hostel names updated
  - Gogotia → Brahmaputra/Sindhu/Sutlej/Yamuna

### New Files:
- **`run_app.bat`** - Windows batch launcher
- **`STARTUP_GUIDE.md`** - Quick start guide
- **`CHANGES_SUMMARY.md`** - Summary of all changes
- **`SETUP_COMPLETE.md`** - This file

---

## 🔧 Prerequisites

### Required:
1. **Python 3.8+**
   ```bash
   python --version
   ```

2. **Ollama** (https://ollama.ai)
   ```bash
   ollama --version
   ```
   
   **Windows Installation:**
   ```bash
   choco install ollama
   # or download from https://ollama.ai
   ```

3. **Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Detailed Startup Flow

### When you run `python app.py`:

```
1. Python loads the app module
   ↓
2. check_ollama_running() checks if Ollama is active
   ↓
3. If Ollama NOT running:
   • Starts "ollama serve" in new console window
   • Waits 3 seconds for server to initialize
   • Checks connection (max 15 attempts, 1 sec each)
   • If ready: "Ollama server is ready!"
   ↓
4. Starts "ollama run dolphin-llama3" in new console window
   • Model begins loading in background
   • (First run: ~4GB download, takes 5-10 min)
   ↓
5. Flask app starts
   • Ready to accept requests
   • AI chatbot ready when model is loaded
   ↓
6. Browser: Open http://localhost:5000
```

---

## ✅ Verification Checklist

### Check 1: Ollama is Running
```bash
ollama list
```
Should show `dolphin-llama3` as available.

### Check 2: Flask App is Accessible
Open in browser: http://localhost:5000
Should show: "Welcome to Jakarta Hostel Management System"

### Check 3: AI Chatbot Works
1. Login to the app (use demo credentials if available)
2. Navigate to: "Hostel Bot" in menu
3. Try asking: "What are hostel rules?"
4. If you get a response: ✅ AI is working!

### Check 4: See Ollama Processes
```bash
tasklist | find "ollama"
```
Should show 2 ollama processes running.

---

## 📊 Key Features Implemented

### Auto-Start Ollama
- ✅ Starts in background on app launch
- ✅ Creates new console windows
- ✅ Checks if already running (won't duplicate)
- ✅ Graceful error handling if not installed

### Error Handling
If Ollama is not found:
```
⚠️ WARNING: Ollama is not installed or not in PATH!
   Please install Ollama from: https://ollama.ai
   Or install it via: choco install ollama
   Continuing without AI chatbot support...
```

### Status Messages
The app provides clear feedback:
- 📡 "Starting Ollama server..."
- ⏳ "Waiting for Ollama server to initialize..."
- ✅ "Ollama server is ready!"
- 🤖 "Loading dolphin-llama3 model..."
- ✅ "AI Services are ready!"

---

## 🛠️ Troubleshooting

### Issue: "Ollama is not recognized"
**Solution:** Ollama not in PATH
- Install from: https://ollama.ai
- Or: `choco install ollama`
- Restart terminal/IDE

### Issue: Port 5000 Already in Use
**Solution:** Set different port
```bash
set PORT=5001
python app.py
```

### Issue: Model Takes Very Long to Load
**Note:** First run downloads ~4GB
- Check Ollama model loader window
- Wait 5-10 minutes for download
- Subsequent runs will be faster

### Issue: AI Chatbot Says "Service Not Running"
**Solution:** Model still loading
- Check Ollama model window
- Ensure both Ollama processes are running:
  ```bash
  tasklist | find "ollama"
  ```

### Issue: Permission Denied (Windows UAC)
**Solution:** Run with Admin or modify batch file
```bash
# In run_app.bat, add at top:
@echo off
REM Run as admin (optional)
```

---

## 🎓 How It Works (Technical)

### app.py Startup Sequence:
```python
1. import modules
2. load_dotenv()
3. if __name__ == "__main__":
   a. start_ollama_services()  # NEW!
      - Check if running
      - Start if not
      - Wait for ready
      - Load model
   b. create Flask app
   c. run Flask app
```

### AI Chatbot Flow:
```
User input → /chatbot/message → get_ai_reply()
                                    ↓
                           POST to localhost:11434/api/chat
                                    ↓
                           Ollama processes with model
                                    ↓
                           Returns response
                                    ↓
                           JSON response to frontend
                                    ↓
                           Display in chat UI
```

---

## 📞 Quick Reference

| Task | Command |
|------|---------|
| Run app (auto-start Ollama) | `python app.py` |
| Run with one-click (Windows) | Double-click `run_app.bat` |
| Check Ollama running | `ollama list` |
| See processes | `tasklist \| find "ollama"` |
| Stop Ollama | Close the Ollama console windows |
| Set custom port | `set PORT=5001 && python app.py` |
| Install Ollama | `choco install ollama` |

---

## 🎉 You're All Set!

The application is now fully configured for:
- ✅ Automatic Ollama startup
- ✅ Automatic model loading
- ✅ One-command application launch
- ✅ AI chatbot with local Dolphin-Llama3 model
- ✅ Error handling and feedback

**To start:** Simply run `python app.py` or `run_app.bat`

Enjoy! 🚀

