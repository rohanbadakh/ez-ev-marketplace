# ⚡ Quick Start - GitHub + Hosting in 5 Minutes

## Step 1: GitHub Setup (2 minutes)

```bash
# In your project folder
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

**Need GitHub account?** → [github.com/signup](https://github.com/signup)

**Need Personal Access Token?** → GitHub Settings → Developer settings → Personal access tokens → Generate new token (classic) → Check "repo" → Generate

---

## Step 2: Render Deployment (3 minutes)

1. Go to [render.com](https://render.com) → Sign up with GitHub
2. **New +** → **PostgreSQL** → Create (Free plan)
3. **New +** → **Web Service** → Connect your GitHub repo
4. Settings:
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`
5. Add Environment Variables:
   - `SECRET_KEY` = (random string)
   - `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` = (from PostgreSQL)
6. **Create Web Service** → Wait 5 minutes → Done! ✅

**Your app:** `https://your-app.onrender.com`

---

## 📚 Need More Details?

See `GITHUB_DEPLOYMENT_STEPS.md` for complete step-by-step guide!

---

## 🗄️ Database Setup

**Option 1: PostgreSQL (Render)**
- Use Render's free PostgreSQL
- Convert SQL script (AUTO_INCREMENT → SERIAL, TINYINT → BOOLEAN)

**Option 2: External MySQL**
- Use [db4free.net](https://db4free.net) (free MySQL)
- Use those credentials in Render

---

## ✅ Done!

Your app is live and ready for your college project! 🎓

