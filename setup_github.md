# GitHub Setup Instructions

## Quick Setup

1. **Initialize Git Repository:**
```bash
cd github
git init
git add .
git commit -m "Initial commit: File Organizer v1.0"
```

2. **Create Repository on GitHub:**
   - Go to https://github.com/new
   - Repository name: `file-organizer` (or whatever you want)
   - Make it Public or Private
   - Don't initialize with README (we already have one)
   - Click "Create repository"

3. **Connect and Push:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/file-organizer.git
git branch -M main
git push -u origin main
```

## Files Ready to Upload:
- ✅ organizador_archivos.py (226 lines, clean code)
- ✅ extensiones.json (120+ extensions)
- ✅ README.md (documentation)
- ✅ LICENSE (MIT license)
- ✅ .gitignore (ignores log files)

## Alternative: GitHub CLI
If you have GitHub CLI installed:
```bash
cd github
gh repo create file-organizer --public --source=. --remote=origin --push
```

That's it! Your project will be live on GitHub.
