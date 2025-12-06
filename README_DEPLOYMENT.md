# Quick Deployment Steps

## For Render (Easiest - Recommended)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Ready for deployment"
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. **Go to render.com** → Sign up → New Web Service

3. **Connect GitHub** → Select your repo

4. **Settings:**
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`

5. **Add Environment Variables:**
   - `SECRET_KEY` = (generate random string)
   - `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` = (from your database)

6. **Deploy!** ✅

## For PythonAnywhere

1. Sign up at pythonanywhere.com
2. Upload files via Files tab
3. Create MySQL database
4. Configure web app in Web tab
5. Set environment variables in WSGI file
6. Reload! ✅

## Database Options

- **Render:** Free PostgreSQL (recommended)
- **PythonAnywhere:** Free MySQL included
- **Railway:** Free MySQL with $5 credit
- **External:** db4free.net (free MySQL)

See `DEPLOYMENT_GUIDE.md` for detailed instructions!

