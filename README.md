# 🌿 AI-Based Crop Disease Prediction

A full-stack AI platform to diagnose crop health and optimize agriculture.

---

## 🛠️ QUICK START (Recommended)
Double-click the **`run_project.bat`** file in this folder. It will handle the entire setup for you.

---

## 🐍 BACKEND SETUP (Manual)

### 1. Setup Virtual Environment
```powershell
cd backend
python -m venv venv
```

### 2. Activate (THE IMPORTANT STEP)

**Choose ONE method based on your terminal:**

👉 **PowerShell Fix (Windows Default):**
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\activate
```

👉 **Command Prompt (CMD):**
```cmd
venv\Scripts\activate
```

### 3. Install & Run
```powershell
pip install -r requirements.txt
python app.py
```
*Backend runs on: `http://localhost:5000`*

---

## ⚛️ FRONTEND SETUP

Make sure you have [Node.js](https://nodejs.org/) installed.

```powershell
cd frontend
npm install
npm run dev
```
*Frontend runs on: `http://localhost:5173`*

---

## 🔗 INTEGRATION (Testing)
- **Status Check:** Visit `http://localhost:5000/` in your browser. (Should say "Backend is running")
- **Buttons:** Click any button on the UI.
- **Results:** You should see data returned from the Flask API on your screen.

---

## 🧪 COMMON ERRORS & SOLUTIONS

### 1. "Failed to Fetch / Connect"
**Fix:** Ensure the Python terminal is open and showing "Running on http://0.0.0.0:5000".

### 2. "Module not found"
**Fix:** Ensure you did `pip install -r requirements.txt` (inside venv) or `npm install`.

### 3. Blank React Screen
**Fix:** Open browser console (F12). Check for errors. Usually fixed by `npm install`.

### 4. PowerShell "Scripts are disabled"
**Fix:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` every time you open a new PowerShell window.
