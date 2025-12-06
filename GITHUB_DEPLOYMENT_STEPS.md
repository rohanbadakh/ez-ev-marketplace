# Step-by-Step: GitHub + Free Hosting Guide

Complete guide to get your Flask app on GitHub and hosted for free!

---

## 📋 Part 1: Setting Up GitHub

### Step 1: Create GitHub Account (if you don't have one)

1. Go to [github.com](https://github.com)
2. Click **"Sign up"** (top right)
3. Enter your email, create a password
4. Choose **"Free"** plan
5. Verify your email address

### Step 2: Create a New Repository

1. After logging in, click the **"+"** icon (top right)
2. Select **"New repository"**
3. Fill in:
   - **Repository name:** `ez-ev-marketplace` (or any name you like)
   - **Description:** `Electric Vehicle Marketplace - Flask Application for College Project`
   - **Visibility:** Choose **"Public"** (free accounts can have unlimited public repos)
   - **DO NOT** check "Add a README file" (we already have one)
   - **DO NOT** add .gitignore or license (we have them)
4. Click **"Create repository"**

### Step 3: Copy Repository URL

After creating, you'll see a page with setup instructions. **Copy the repository URL** - it looks like:
```
https://github.com/YOUR_USERNAME/ez-ev-marketplace.git
```
Keep this URL handy!

---

## 📋 Part 2: Adding Your Project to GitHub

### Step 4: Open Terminal/Command Prompt

**On Windows:**
- Press `Win + R`
- Type `cmd` and press Enter
- OR right-click in your project folder → "Open in Terminal"

**On Mac:**
- Press `Cmd + Space`, type "Terminal", press Enter

**On Linux:**
- Press `Ctrl + Alt + T`

### Step 5: Navigate to Your Project Folder

In the terminal, type:
```bash
cd "C:\Users\rohan\OneDrive\Desktop\flaskapp_ev"
```

Or if you're already in the folder, you can skip this step.

### Step 6: Check if Git is Installed

Type:
```bash
git --version
```

**If you see a version number:** ✅ Git is installed, continue to Step 7

**If you see an error:** ❌ Install Git first:
- Download from: [git-scm.com/downloads](https://git-scm.com/downloads)
- Install with default settings
- Restart your terminal after installation

### Step 7: Initialize Git Repository

Type these commands one by one:

```bash
git init
```

This creates a `.git` folder in your project (hidden folder).

### Step 8: Add All Files to Git

```bash
git add .
```

This stages all your files for commit (the `.` means "all files in current directory").

### Step 9: Create Your First Commit

```bash
git commit -m "Initial commit - Flask EV Marketplace application"
```

This saves your files to Git with a message.

### Step 10: Rename Branch to Main (if needed)

```bash
git branch -M main
```

This ensures your branch is called "main" (GitHub's default).

### Step 11: Connect to GitHub Repository

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

**Example:**
```bash
git remote add origin https://github.com/rohan123/ez-ev-marketplace.git
```

### Step 12: Push to GitHub

```bash
git push -u origin main
```

**First time?** GitHub will ask for login:
- Username: Your GitHub username
- Password: **Use a Personal Access Token** (see below)

---

## 🔐 Part 3: Creating Personal Access Token (For Password)

GitHub requires a token instead of password:

### Step 13: Create Personal Access Token

1. Go to GitHub.com → Click your profile picture (top right)
2. Click **"Settings"**
3. Scroll down → Click **"Developer settings"** (left sidebar)
4. Click **"Personal access tokens"** → **"Tokens (classic)"**
5. Click **"Generate new token"** → **"Generate new token (classic)"**
6. Fill in:
   - **Note:** `Flask App Deployment`
   - **Expiration:** Choose 90 days (or longer)
   - **Scopes:** Check **"repo"** (this gives full repository access)
7. Click **"Generate token"** at bottom
8. **COPY THE TOKEN IMMEDIATELY** (you won't see it again!)
9. Use this token as your password when pushing

### Step 14: Push Again (if first attempt failed)

```bash
git push -u origin main
```

When prompted:
- Username: `YOUR_GITHUB_USERNAME`
- Password: `PASTE_YOUR_TOKEN_HERE`

---

## ✅ Part 4: Verify Upload

### Step 15: Check GitHub

1. Go to your repository on GitHub
2. Refresh the page
3. You should see all your files! ✅

**Files you should see:**
- `app.py`
- `requirements.txt`
- `templates/` folder
- `static/` folder
- `README.md`
- `.gitignore`
- `Procfile`
- etc.

---

## 🚀 Part 5: Deploy to Render (Free Hosting)

### Step 16: Sign Up for Render

1. Go to [render.com](https://render.com)
2. Click **"Get Started for Free"**
3. Sign up with your GitHub account (easiest way!)
4. Authorize Render to access your GitHub

### Step 17: Create Database

1. In Render dashboard, click **"New +"** (top right)
2. Select **"PostgreSQL"**
3. Configure:
   - **Name:** `ez-ev-db`
   - **Database:** `ez_ev_db`
   - **User:** `ez_ev_user`
   - **Plan:** Select **"Free"**
4. Click **"Create Database"**
5. Wait 2-3 minutes for database to be created
6. **Copy the connection details** (you'll need these):
   - Internal Database URL (or individual fields)

### Step 18: Deploy Web Service

1. In Render dashboard, click **"New +"**
2. Select **"Web Service"**
3. Click **"Connect account"** if not already connected
4. Select your repository: `ez-ev-marketplace`
5. Click **"Connect"**

### Step 19: Configure Web Service

Fill in the settings:

**Basic Settings:**
- **Name:** `ez-ev-marketplace` (or any name)
- **Region:** Choose closest to you
- **Branch:** `main`
- **Root Directory:** (leave empty)
- **Runtime:** `Python 3`
- **Build Command:** 
  ```
  pip install -r requirements.txt
  ```
- **Start Command:**
  ```
  gunicorn app:app
  ```

### Step 20: Add Environment Variables

Scroll down to **"Environment Variables"** section, click **"Add Environment Variable"** for each:

1. **SECRET_KEY**
   - Key: `SECRET_KEY`
   - Value: Generate a random string (you can use: `python -c "import secrets; print(secrets.token_hex(32))"` in terminal)

2. **DB_HOST**
   - Key: `DB_HOST`
   - Value: From your PostgreSQL database (looks like: `dpg-xxxxx-a.oregon-postgres.render.com`)

3. **DB_USER**
   - Key: `DB_USER`
   - Value: From your PostgreSQL database

4. **DB_PASSWORD**
   - Key: `DB_PASSWORD`
   - Value: From your PostgreSQL database

5. **DB_NAME**
   - Key: `DB_NAME`
   - Value: From your PostgreSQL database (usually: `ez_ev_db`)

**To find database credentials:**
- Go to your PostgreSQL database in Render
- Click on it
- Look at "Connections" section
- Copy the values

### Step 21: Deploy!

1. Scroll down
2. Click **"Create Web Service"**
3. Wait 5-10 minutes for deployment
4. You'll see build logs - watch for any errors

### Step 22: Your App is Live! 🎉

Once deployment completes:
- Your app URL will be: `https://ez-ev-marketplace.onrender.com` (or similar)
- Click the URL to open your live app!

---

## 🗄️ Part 6: Setting Up Database (Important!)

### Step 23: Convert MySQL to PostgreSQL (if using Render)

Since Render uses PostgreSQL, you have two options:

**Option A: Use PostgreSQL (Recommended)**
1. Your SQL script needs minor changes for PostgreSQL
2. See conversion guide below

**Option B: Use External MySQL**
1. Sign up at [db4free.net](https://db4free.net) (free MySQL)
2. Create database there
3. Use those credentials in Render environment variables

### Step 24: Run Database Script

**If using PostgreSQL on Render:**

1. Go to your PostgreSQL database in Render
2. Click **"Connect"** → **"psql"** (or use a PostgreSQL client)
3. Run your SQL script (with PostgreSQL syntax)

**PostgreSQL Changes Needed:**
- `AUTO_INCREMENT` → `SERIAL`
- `TINYINT(1)` → `BOOLEAN`
- `INT` → `INTEGER` (same, but explicit)
- Remove backticks around table/column names

**Quick Conversion:**
```sql
-- MySQL:
CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    verified TINYINT(1) DEFAULT 0
);

-- PostgreSQL:
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    verified BOOLEAN DEFAULT FALSE
);
```

---

## 📝 Complete Command Summary

Here are all commands in order (copy-paste ready):

```bash
# Navigate to project (adjust path if needed)
cd "C:\Users\rohan\OneDrive\Desktop\flaskapp_ev"

# Initialize Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Flask EV Marketplace application"

# Rename branch
git branch -M main

# Add remote (REPLACE WITH YOUR URL)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git push -u origin main
```

---

## 🆘 Troubleshooting

### "fatal: not a git repository"
- Make sure you're in the project folder
- Run `git init` first

### "remote origin already exists"
- Run: `git remote remove origin`
- Then add it again

### "Authentication failed"
- Make sure you're using Personal Access Token, not password
- Token must have "repo" scope

### "Failed to push"
- Check your internet connection
- Verify repository URL is correct
- Make sure you've committed files first (`git commit`)

### "Module not found" on Render
- Check `requirements.txt` has all dependencies
- Rebuild the service

### "Database connection failed"
- Double-check environment variables
- Verify database is running
- Check connection string format

---

## ✅ Final Checklist

Before presenting your project:

- [ ] Code is on GitHub
- [ ] App is deployed and live
- [ ] Database is set up and populated
- [ ] All features work on live site
- [ ] You have the live URL to share
- [ ] Screenshots of the live application
- [ ] Documentation is complete

---

## 🎓 For Your Presentation

**What to show:**
1. **Live Application URL** - `https://your-app.onrender.com`
2. **GitHub Repository** - `https://github.com/your-username/repo-name`
3. **Features Demo** - Walk through the live site
4. **Code Walkthrough** - Show key files on GitHub
5. **Database Schema** - Explain your database design

**Tips:**
- Test everything on the live site before presentation
- Have backup screenshots ready
- Practice the demo
- Be ready to explain your deployment process

---

## 🎉 You're Done!

Your Flask application is now:
- ✅ On GitHub (version controlled)
- ✅ Hosted for free (live on the internet)
- ✅ Ready for your college project presentation!

**Your live URL:** `https://your-app-name.onrender.com`

Good luck with your project! 🚀

