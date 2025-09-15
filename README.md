# Simple Flask CRUD

A minimal CRUD (Create, Read, Update, Delete) app using Flask and SQLite.

## Run locally

1. Create virtual env:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   ```
2. Install:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   python app.py
   ```
4. Open http://127.0.0.1:5000

## Git / GitHub

Initialize git, commit, create a repo on GitHub, and push:

```bash
git init
git add .
git commit -m "Initial commit - simple Flask CRUD"
# create repo on GitHub (web) OR use GitHub CLI:
# gh repo create <your-username>/simple-flask-crud --public --source=. --remote=origin --push
git remote add origin https://github.com/<your-username>/simple-flask-crud.git
git branch -M main
git push -u origin main
```

After pushing, your project will be available at:
`https://github.com/<your-username>/simple-flask-crud`
