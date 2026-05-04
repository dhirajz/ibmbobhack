# 🔧 Installation Troubleshooting Guide

## Common Installation Issues and Solutions

---

## Issue 1: IBM Cloud SDK Installation Error

### Error Message:
```
ModuleNotFoundError: No module named 'pkg_resources'
error: subprocess-exited-with-error
```

### Solution Options:

#### Option A: Upgrade pip and setuptools first (Recommended)
```bash
# Activate virtual environment first
cd backend
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# or
venv\Scripts\activate.bat     # Windows CMD
# or
source venv/bin/activate      # Mac/Linux

# Upgrade pip, setuptools, and wheel
python -m pip install --upgrade pip setuptools wheel

# Then install requirements
pip install -r requirements.txt
```

#### Option B: Install dependencies in stages
```bash
# Stage 1: Core dependencies
pip install fastapi uvicorn[standard] pydantic pydantic-settings python-dotenv

# Stage 2: HTTP clients
pip install httpx requests

# Stage 3: Testing
pip install pytest pytest-asyncio

# Stage 4: IBM services (one at a time)
pip install setuptools>=65.0.0 wheel>=0.38.0
pip install ibm-cloud-sdk-core==3.19.3
pip install ibm-watson-machine-learning==1.0.350
pip install cloudant==2.15.0

# Stage 5: Remaining
pip install python-multipart
```

#### Option C: Use alternative IBM SDK versions
If the above doesn't work, try these alternative versions:

```bash
# Try latest versions
pip install ibm-watson-machine-learning --upgrade
pip install ibm-cloud-sdk-core --upgrade
pip install cloudant --upgrade
```

---

## Issue 2: Python Version Compatibility

### Problem:
Some packages may not work with Python 3.10 from Windows Store.

### Solution:
Use Python from python.org instead:

1. Download Python 3.9 or 3.11 from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Recreate virtual environment:
   ```bash
   cd backend
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt
   ```

---

## Issue 3: Virtual Environment Not Activating

### Windows PowerShell Execution Policy Error:
```
.\venv\Scripts\Activate.ps1 : File cannot be loaded because running scripts is disabled
```

### Solution:
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again
.\venv\Scripts\Activate.ps1
```

### Alternative: Use Command Prompt instead
```cmd
cd backend
venv\Scripts\activate.bat
```

---

## Issue 4: Cloudant Installation Issues

### If Cloudant fails to install:

```bash
# Install dependencies first
pip install requests>=2.31.0

# Then install cloudant
pip install cloudant==2.15.0
```

---

## Issue 5: Frontend npm install Issues

### Error: EACCES or permission denied

#### Windows Solution:
```bash
# Run as Administrator or:
npm cache clean --force
npm install --no-optional
```

#### Mac/Linux Solution:
```bash
sudo npm install -g npm@latest
npm cache clean --force
npm install
```

---

## Minimal Installation (For Testing)

If you just want to test the structure without IBM services:

```bash
# Backend - Minimal
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install fastapi uvicorn[standard] pydantic pydantic-settings python-dotenv

# Frontend
cd frontend
npm install react react-dom react-router-dom axios @mui/material @emotion/react @emotion/styled
npm install -D vite @vitejs/plugin-react
```

---

## Verification Commands

### Check Python Version:
```bash
python --version
# Should be 3.9 or higher
```

### Check pip Version:
```bash
pip --version
# Should be 23.0 or higher
```

### Check Virtual Environment:
```bash
# Windows
where python
# Should show path inside venv folder

# Mac/Linux
which python
# Should show path inside venv folder
```

### List Installed Packages:
```bash
pip list
```

---

## Alternative: Use Docker (Advanced)

If installation continues to fail, consider using Docker:

### Create Dockerfile (backend):
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

### Run with Docker:
```bash
docker build -t viva-backend .
docker run -p 8000:8000 --env-file .env viva-backend
```

---

## Getting Help

If issues persist:

1. **Check Python Version**: Ensure you're using Python 3.9-3.11
2. **Update pip**: `python -m pip install --upgrade pip`
3. **Clear Cache**: `pip cache purge`
4. **Recreate venv**: Delete venv folder and create new one
5. **Check Internet**: Ensure stable connection to PyPI

---

## Success Checklist

After installation, verify:

- [ ] Virtual environment activates without errors
- [ ] `pip list` shows all required packages
- [ ] `python main.py` starts without import errors
- [ ] Can access http://localhost:8000/health
- [ ] Frontend `npm run dev` starts successfully

---

## Quick Fix Script (Windows PowerShell)

Save this as `fix_install.ps1`:

```powershell
# Navigate to backend
cd backend

# Remove old venv if exists
if (Test-Path venv) {
    Remove-Item -Recurse -Force venv
}

# Create new venv
python -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip setuptools wheel

# Install in stages
pip install fastapi uvicorn[standard] pydantic pydantic-settings python-dotenv
pip install httpx requests pytest pytest-asyncio python-multipart
pip install setuptools>=65.0.0 wheel>=0.38.0
pip install ibm-cloud-sdk-core==3.19.3
pip install ibm-watson-machine-learning==1.0.350
pip install cloudant==2.15.0

Write-Host "Installation complete! Run 'python main.py' to start the server."
```

Run with:
```powershell
.\fix_install.ps1
```

---

## Contact & Resources

- **Python Downloads**: https://www.python.org/downloads/
- **pip Documentation**: https://pip.pypa.io/
- **IBM Watson SDK**: https://github.com/IBM/watson-machine-learning-sdk
- **FastAPI Docs**: https://fastapi.tiangolo.com/

---

**Remember**: Always activate the virtual environment before running any pip or python commands!