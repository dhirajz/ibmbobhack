# 🚀 Setup and Run Guide
## Adaptive Viva Examiner - Complete Setup Instructions

This guide will help you set up and run the Adaptive Viva Examiner system from scratch.

---

## 📋 Prerequisites

Before you begin, ensure you have:

- ✅ **Python 3.9+** installed ([Download](https://www.python.org/downloads/))
- ✅ **Node.js 18+** and npm installed ([Download](https://nodejs.org/))
- ✅ **Git** installed ([Download](https://git-scm.com/))
- ✅ **IBM Cloud Account** with:
  - IBM watsonx.ai instance provisioned
  - IBM Cloudant database created
- ✅ **Code Editor** (VS Code recommended)

---

## 🔧 Step 1: IBM Services Setup

### 1.1 IBM watsonx.ai Setup

1. Log in to [IBM Cloud](https://cloud.ibm.com/)
2. Navigate to **Catalog** → **AI / Machine Learning** → **watsonx.ai**
3. Create a new instance (Lite plan available)
4. Once created, go to **Manage** → **Access (IAM)**
5. Create an API key and save it securely
6. Note your **Project ID** from the watsonx.ai dashboard

### 1.2 IBM Cloudant Setup

1. In IBM Cloud, navigate to **Catalog** → **Databases** → **Cloudant**
2. Create a new instance (Lite plan available)
3. Once created, go to **Service Credentials**
4. Create new credentials and note:
   - `url` (Cloudant URL)
   - `apikey` (Cloudant API key)
   - `username`
5. Go to **Manage** → **Launch Dashboard**
6. Create a new database named: `viva_sessions`

**For detailed IBM setup instructions, see [docs/IBM_SETUP.md](docs/IBM_SETUP.md)**

---

## 📦 Step 2: Clone and Setup Project

### 2.1 Clone Repository (or use existing directory)

```bash
cd p:/zhacks/ibmbobhack
```

### 2.2 Verify Project Structure

Your project should have this structure:
```
ibmbobhack/
├── backend/
│   ├── agents/
│   ├── config/
│   ├── models/
│   ├── services/
│   ├── tests/
│   ├── main.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── .env
└── docs/
```

---

## 🐍 Step 3: Backend Setup

### 3.1 Navigate to Backend Directory

```bash
cd backend
```

### 3.2 Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3.3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 3.4 Configure Environment Variables

Edit `backend/.env` file with your IBM credentials:

```env
# IBM watsonx.ai
WATSONX_API_KEY=your_watsonx_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2

# IBM Cloudant
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key_here
CLOUDANT_USERNAME=your_cloudant_username_here

# App Config
BACKEND_PORT=8000
CORS_ORIGINS=http://localhost:3000
MAX_QUESTIONS_PER_SESSION=5
```

**⚠️ Important:** Replace all placeholder values with your actual IBM credentials!

### 3.5 Verify Backend Setup

```bash
python main.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Test the API:
- Open browser: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

Press `Ctrl+C` to stop the server.

---

## ⚛️ Step 4: Frontend Setup

### 4.1 Open New Terminal and Navigate to Frontend

```bash
cd frontend
```

### 4.2 Install Dependencies

```bash
npm install
```

This will install:
- React 18
- Material-UI
- React Router
- Axios
- Vite

### 4.3 Configure Environment Variables

Verify `frontend/.env` file:

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Adaptive Viva Examiner
```

### 4.4 Verify Frontend Setup

```bash
npm run dev
```

You should see:
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:3000/
➜  Network: use --host to expose
```

Open browser: http://localhost:3000

Press `Ctrl+C` to stop the server.

---

## 🚀 Step 5: Run the Complete Application

### 5.1 Start Backend (Terminal 1)

```bash
cd backend
# Activate virtual environment first!
python main.py
```

**Keep this terminal running!**

### 5.2 Start Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

**Keep this terminal running!**

### 5.3 Access the Application

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

---

## 🎮 Step 6: Test the Application

### 6.1 Create a Viva Session (Faculty Panel)

1. Open http://localhost:3000
2. You'll see the Faculty Panel
3. Fill in the form:
   - **Student ID**: TEST001
   - **Student Name**: Test Student
   - **Topic**: Database Management Systems
   - **Difficulty**: Medium
   - **Questions**: 5
4. Click **"Start Viva Session"**

### 6.2 Answer Questions (Student Panel)

1. You'll be redirected to the Student Panel
2. Read the first question
3. Type your answer in the text area
4. Click **"Submit Answer"**
5. View the evaluation and feedback
6. Continue with follow-up questions
7. Complete all 5 questions

### 6.3 View Results

1. After completing all questions, you'll be redirected to Results Page
2. View your final score, grade, and detailed feedback
3. Review the complete transcript

---

## 🧪 Step 7: Run Tests (Optional)

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Manual API Testing

```bash
# Health check
curl http://localhost:8000/health

# Get topics
curl http://localhost:8000/api/v1/topics
```

---

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError: No module named 'fastapi'`
```bash
# Solution: Activate virtual environment and reinstall
cd backend
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
```

**Problem**: `Authentication failed` or `Invalid API key`
```bash
# Solution: Check your .env file
# 1. Verify API keys are correct
# 2. Ensure no extra spaces
# 3. Check quotes are not included in values
```

**Problem**: `Connection refused` to Cloudant
```bash
# Solution: 
# 1. Verify Cloudant URL is correct
# 2. Check database 'viva_sessions' exists
# 3. Verify API key has proper permissions
```

### Frontend Issues

**Problem**: `CORS error` in browser console
```bash
# Solution: Check backend CORS_ORIGINS setting
# Ensure it includes http://localhost:3000
```

**Problem**: `Cannot connect to API`
```bash
# Solution:
# 1. Verify backend is running on port 8000
# 2. Check frontend/.env has correct VITE_API_BASE_URL
# 3. Restart both servers
```

**Problem**: `npm install` fails
```bash
# Solution: Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### IBM Services Issues

**Problem**: `watsonx.ai quota exceeded`
```bash
# Solution:
# 1. Check your IBM Cloud usage
# 2. Wait for quota reset
# 3. Consider upgrading plan
```

**Problem**: `Model not found`
```bash
# Solution: Verify model ID in .env
# Should be: ibm/granite-13b-chat-v2
```

---

## 📊 System Requirements

### Minimum Requirements
- **CPU**: 2 cores
- **RAM**: 4 GB
- **Disk**: 2 GB free space
- **Internet**: Stable connection for IBM services

### Recommended Requirements
- **CPU**: 4+ cores
- **RAM**: 8+ GB
- **Disk**: 5+ GB free space
- **Internet**: High-speed connection

---

## 🔒 Security Notes

1. **Never commit `.env` files** to version control
2. **Keep API keys secure** and rotate regularly
3. **Use environment variables** for all sensitive data
4. **Enable HTTPS** in production
5. **Implement rate limiting** for production use

---

## 📚 Additional Resources

- **[QUICKSTART.md](QUICKSTART.md)** - Step-by-step implementation guide
- **[TECHNICAL_SPEC.md](TECHNICAL_SPEC.md)** - Detailed technical documentation
- **[docs/IBM_SETUP.md](docs/IBM_SETUP.md)** - IBM services setup guide
- **[docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md)** - Demo presentation guide
- **[README.md](README.md)** - Project overview

---

## 🎯 Quick Commands Reference

### Backend
```bash
# Start backend
cd backend
python main.py

# Run tests
pytest tests/ -v

# Check dependencies
pip list
```

### Frontend
```bash
# Start frontend
cd frontend
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## ✅ Success Checklist

Before demo/presentation, verify:

- [ ] Backend starts without errors
- [ ] Frontend loads successfully
- [ ] Can create a viva session
- [ ] Questions are generated
- [ ] Answers are evaluated
- [ ] Follow-up questions adapt to performance
- [ ] Results page displays correctly
- [ ] All IBM services are working
- [ ] No console errors

---

## 🎉 You're Ready!

Your Adaptive Viva Examiner is now set up and running!

### Next Steps:
1. ✅ Test all features thoroughly
2. ✅ Prepare your demo using [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md)
3. ✅ Practice the 3-minute presentation
4. ✅ Have backup plans ready

---

## 💡 Tips for Success

1. **Test Early**: Run through the complete flow multiple times
2. **Prepare Answers**: Have sample answers ready for demo
3. **Check Connectivity**: Ensure stable internet for IBM services
4. **Monitor Credits**: Keep track of watsonx.ai usage
5. **Have Backups**: Screenshot results in case of issues

---

## 📞 Need Help?

If you encounter issues:
1. Check the troubleshooting section above
2. Review error messages carefully
3. Verify all environment variables
4. Check IBM Cloud service status
5. Review the documentation files

---

**Good luck with your IBM Bob Dev Day Hackathon! 🚀**

**Built with ❤️ using IBM watsonx.ai and Bob**