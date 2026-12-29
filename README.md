# Research Desk

A single CrewAI agent that searches DuckDuckGo and writes a report with Gemini.

## 1. Get a key
Open https://aistudio.google.com/apikey and create a free key.

## 2. Run on your computer (Python 3.12)
    python -m venv .venv
    .venv\Scripts\activate        # Windows
    source .venv/bin/activate     # Mac/Linux
    pip install -r requirements.txt
    streamlit run app.py

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your key in it.

## 3. Upload to GitHub
1. On github.com click New repository, name it `ai-research-agent`, and create it.
2. Click "uploading an existing file".
3. Drag in everything inside this folder, including `.streamlit` and `.gitignore`
   (turn on "show hidden files"). Never upload `secrets.toml`.
4. Click Commit changes. `app.py` must be at the top level of the repository.

## 4. Deploy on Streamlit Cloud
1. Sign in at https://share.streamlit.io with GitHub.
2. Click Create app, choose your repository, branch `main`, file `app.py`.
3. Open Advanced settings, choose Python 3.12, and in Secrets paste:
       GEMINI_API_KEY = "your-key"
4. Click Deploy. The first build takes a few minutes.

## Free limits
Limits belong to your Google project, per model. The app tries these in order:
gemini-helium, gemini-4-hydrogen, gemini-3.8-flash, gemini-3.5-flash-lite.
All visitors share your key's quota. More keys in the same project do not add quota.
With many users, ask them to use their own key (sidebar) or enable billing.

## Common problems
- "API key not valid": check the key in Secrets, including the quotes.
- "Web search returned no results": DuckDuckGo is throttling. Wait and retry.
- Install errors: check that Python 3.12 is selected.
