# AI Code Debugger App

An AI-powered Streamlit application that detects, explains, and helps fix coding errors from uploaded code screenshots.

## ✨ Features

- Upload up to **3 code images** (`.png`, `.jpg`, `.jpeg`)
- Get either:
  - **Hints** (guided debugging support), or
  - **Solution with code** (direct fix suggestions)
- Clean Streamlit UI with sidebar controls
- Built-in validation and user-friendly error handling

## 🧱 Tech Stack

- **Python**
- **Streamlit** (UI)
- **Pillow (PIL)** (image processing)
- Custom AI integration via `api_calling.py`

## 📁 Project Structure

```text
AI_Code_Debugger_App/
├── app.py
├── api_calling.py
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### 1) Clone the repository

```bash
git clone https://github.com/TasnimTaz/AI_Code_Debugger_App.git
cd AI_Code_Debugger_App
```

### 2) Create and activate a virtual environment (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure API access

Set your required API key(s) used by `api_calling.py` (example):

```powershell
setx OPENAI_API_KEY "your_api_key_here"
```

> Restart terminal after `setx` so environment variables are loaded.

### 5) Run the app

```bash
streamlit run app.py
```

## 🖥️ How to Use

1. Open the app in your browser.
2. Upload one or more code screenshots (max 3).
3. Select an option:
   - `Hints`
   - `Solution with code`
4. Click **Debug Code**.
5. Review AI-generated output.

## ⚠️ Validation & Error Handling

The app already handles common issues:

- No image uploaded
- Option not selected
- More than 3 images uploaded
- Temporary AI service/API failure

## 🛠️ Recommended Improvements

- Add OCR for better text extraction from screenshots
- Support direct code paste input (in addition to images)
- Add chat history/session export
- Add unit and integration tests
- Add logging and observability

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository  
2. Create a feature branch  
3. Commit changes  
4. Open a Pull Request

## 📄 License

Add your license here (e.g., MIT License).

## 👤 Author

**Tasnim Taz**  
GitHub: [@TasnimTaz](https://github.com/TasnimTaz)
