# Free Hosting Guide for EZ EV Marketplace

This guide will help you deploy your Flask application for free. Perfect for college projects!

## 🎯 Recommended Free Hosting Options

### Option 1: Render (Recommended - Easiest)
**Best for:** Quick deployment, automatic SSL, easy database setup
**Free Tier:** ✅ Free web service + free PostgreSQL database

### Option 2: PythonAnywhere
**Best for:** Beginners, simple setup, includes MySQL
**Free Tier:** ✅ Free account with limitations

### Option 3: Railway
**Best for:** Modern platform, good free tier
**Free Tier:** ✅ $5 credit monthly (usually enough for small projects)

---

## 🚀 Option 1: Deploy to Render (Recommended)

### Step 1: Prepare Your Code

1. **Create a GitHub account** (if you don't have one)
2. **Create a new repository** on GitHub
3. **Push your code** to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### Step 2: Set Up Database on Render

1. Go to [render.com](https://render.com) and sign up (free)
2. Click **"New +"** → **"PostgreSQL"**
3. Name it: `ez-ev-db`
4. Select **"Free"** plan
5. Click **"Create Database"**
6. **Copy the connection details** (you'll need these later)

### Step 3: Deploy Web Service

1. On Render dashboard, click **"New +"** → **"Web Service"**
2. Connect your GitHub repository
3. Configure:
   - **Name:** `ez-ev-marketplace`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
4. Click **"Advanced"** and add **Environment Variables:**
   ```
   SECRET_KEY=your-random-secret-key-here
   DB_HOST=your-postgres-host-from-render
   DB_USER=your-postgres-user
   DB_PASSWORD=your-postgres-password
   DB_NAME=your-postgres-database-name
   ```
5. Click **"Create Web Service"**
6. Wait for deployment (5-10 minutes)

### Step 4: Update Database Connection

Since Render uses PostgreSQL, you'll need to:
- Option A: Use PostgreSQL instead of MySQL (recommended)
- Option B: Use a free MySQL hosting service

**For PostgreSQL (Recommended):**
1. Update `requirements.txt`:
   ```
   psycopg2-binary==2.9.9
   ```
2. Update `app.py` database connection (see below)

---

## 🐍 Option 2: Deploy to PythonAnywhere

### Step 1: Create Account
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com)
2. Sign up for **"Beginner"** account (free)

### Step 2: Upload Your Code
1. Go to **"Files"** tab
2. Upload your project files
3. Or use **"Consoles"** → **"Bash console"** and clone from GitHub:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   ```

### Step 3: Set Up Database
1. Go to **"Databases"** tab
2. Click **"Initialize MySQL"**
3. Create your database and tables using the MySQL console

### Step 4: Configure Web App
1. Go to **"Web"** tab
2. Click **"Add a new web app"**
3. Select **"Flask"** and **"Python 3.10"**
4. Set **Source code:** `/home/YOUR_USERNAME/YOUR_PROJECT_FOLDER`
5. Set **WSGI file:** `/var/www/YOUR_USERNAME_pythonanywhere_com_wsgi.py`
6. Edit WSGI file:
   ```python
   import sys
   path = '/home/YOUR_USERNAME/YOUR_PROJECT_FOLDER'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```
7. Set **Working directory:** `/home/YOUR_USERNAME/YOUR_PROJECT_FOLDER`
8. Click **"Reload"**

### Step 5: Set Environment Variables
1. In WSGI file, add before `from app import app`:
   ```python
   import os
   os.environ['DB_HOST'] = 'YOUR_USERNAME.mysql.pythonanywhere-services.com'
   os.environ['DB_USER'] = 'YOUR_USERNAME'
   os.environ['DB_PASSWORD'] = 'YOUR_PASSWORD'
   os.environ['DB_NAME'] = 'YOUR_USERNAME$database_name'
   os.environ['SECRET_KEY'] = 'your-secret-key'
   ```

---

## 🚂 Option 3: Deploy to Railway

### Step 1: Create Account
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub

### Step 2: Create New Project
1. Click **"New Project"**
2. Select **"Deploy from GitHub repo"**
3. Choose your repository

### Step 3: Add Database
1. Click **"New"** → **"Database"** → **"MySQL"**
2. Railway will automatically add connection variables

### Step 4: Set Environment Variables
1. Go to your service → **"Variables"**
2. Add:
   ```
   SECRET_KEY=your-secret-key
   ```
3. Database variables are added automatically

### Step 5: Deploy
Railway will automatically detect your Flask app and deploy it!

---

## 📝 Important: Database Migration

### If Using PostgreSQL (Render):

Update `app.py`:
```python
import psycopg2
from psycopg2.extras import RealDictCursor

def get_db_connection():
    return psycopg2.connect(
        host=os.environ.get('DB_HOST'),
        user=os.environ.get('DB_USER'),
        password=os.environ.get('DB_PASSWORD'),
        database=os.environ.get('DB_NAME'),
        cursor_factory=RealDictCursor
    )
```

Update `requirements.txt`:
```
psycopg2-binary==2.9.9
```

### If Staying with MySQL:

For free MySQL hosting, use:
- **FreeMySQLHosting.net** (free tier)
- **db4free.net** (free tier)
- **PlanetScale** (free tier, but uses different syntax)

---

## 🔒 Security Checklist

Before deploying:
- [ ] Change `SECRET_KEY` to a random string
- [ ] Never commit `.env` file (it's in `.gitignore`)
- [ ] Use environment variables for all sensitive data
- [ ] Remove hardcoded passwords from code

---

## 📋 Pre-Deployment Checklist

- [ ] All code is pushed to GitHub
- [ ] `requirements.txt` is up to date
- [ ] `Procfile` exists (for Render/Railway)
- [ ] Database connection uses environment variables
- [ ] `.gitignore` includes sensitive files
- [ ] Tested locally with environment variables

---

## 🎓 For Your College Project Presentation

### What to Include:
1. **Live URL** - Share the hosted application link
2. **GitHub Repository** - Show your code
3. **Database Schema** - Include in documentation
4. **Features Demo** - Walk through the application
5. **Screenshots** - Before/after deployment

### Tips:
- Deploy early to avoid last-minute issues
- Test all features after deployment
- Keep a backup of your database
- Document any issues you encountered

---

## 🆘 Troubleshooting

### Common Issues:

1. **"Module not found"**
   - Check `requirements.txt` includes all dependencies
   - Rebuild the service

2. **"Database connection failed"**
   - Verify environment variables are set correctly
   - Check database is running
   - Verify connection string format

3. **"Application error"**
   - Check logs in hosting platform
   - Verify `Procfile` or start command is correct
   - Check Python version compatibility

4. **"Static files not loading"**
   - Verify `static` folder is in repository
   - Check file paths in templates

---

## 📚 Additional Resources

- [Render Documentation](https://render.com/docs)
- [PythonAnywhere Help](https://help.pythonanywhere.com)
- [Railway Documentation](https://docs.railway.app)
- [Flask Deployment Guide](https://flask.palletsprojects.com/en/latest/deploying/)

---

## ✅ Quick Start (Render - Fastest)

1. Push code to GitHub
2. Sign up at render.com
3. Create PostgreSQL database (free)
4. Create Web Service → Connect GitHub
5. Add environment variables
6. Deploy!

**Your app will be live at:** `https://your-app-name.onrender.com`

Good luck with your college project! 🎓🚀

