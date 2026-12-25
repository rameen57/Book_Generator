# Book Generator

Streamlit app that recommends books by genre and lets the user pick and rate a recommendation. Recommendations are generated with the Groq API.

## Repository contents

```
app.py            # Streamlit application
requirements.txt  # streamlit, python-dotenv, requests
.gitignore        # ignores .env and __pycache__/
```

## Requirements

- Python 3.10 or newer
- Visual Studio Code (Python extension recommended)
- A Groq API key from the Groq console

## How to run in VS Code

1. Clone and open the project:

   ```bash
   git clone https://github.com/rameen57/Book_Generator.git
   cd Book_Generator
   code .
   ```

2. Create a file named `.env` in the project folder (next to `app.py`):

   ```dotenv
   GROQ_API_KEY=your_key_here
   GROQ_API_URL=https://api.groq.com/openai/v1/chat/completions
   ```

3. Open the integrated terminal (**Terminal > New Terminal**) and run:

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux:
   # source .venv/bin/activate
   python -m pip install -r requirements.txt
   streamlit run app.py
   ```

   If PowerShell blocks the activation script, run `.venv\Scripts\activate` in Command Prompt instead, or run the commands with `.venv\Scripts\python.exe` directly.

4. Open the URL Streamlit prints (default: <http://localhost:8501>).

## How to use

1. Enter a genre (for example `thriller`, `romance`, or `sci-fi`).
2. Choose the language (**English** or **Urdu**).
3. Click **Get Recommendations** to display the top five books.
4. Select a book, choose a rating from 1 to 5, and click **Submit Rating**.

## Notes

- Never commit `.env`. It is already listed in `.gitignore`.
- The app requires an internet connection and a valid Groq API key; it does not work offline.
- The optional `GROQ_MODEL` environment variable overrides the default model `meta-llama/llama-4-maverick-17b-128e-instruct`. If Groq reports that the model is unavailable, set `GROQ_MODEL` to a current model from the Groq console.
- Ratings only display a confirmation in the interface; they are not stored between sessions.
