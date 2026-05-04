# 🤖 Adaptive Viva Examiner

An AI-powered adaptive viva examination system built for the IBM Bob Dev Day Hackathon. This system conducts intelligent oral examinations that adapt to student performance in real-time using IBM watsonx.ai and multi-agent architecture.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![React](https://img.shields.io/badge/react-18+-blue.svg)
![FastAPI](https://img.shields.io/badge/fastapi-0.104+-green.svg)

---

## 🎯 Overview

The Adaptive Viva Examiner is a multi-agent system that:
- ✅ Conducts viva examinations via text (voice optional)
- ✅ Generates adaptive follow-up questions based on performance
- ✅ Evaluates answers in real-time with detailed feedback
- ✅ Adjusts difficulty dynamically (easy → medium → hard)
- ✅ Provides comprehensive results with transcripts

---

## 🏗️ Architecture

### Multi-Agent System

```
┌─────────────────────────────────────────────────────────┐
│                  Session Controller                      │
│              (Orchestrates Workflow)                     │
└─────────────────────────────────────────────────────────┘
           │              │              │
    ┌──────────┐   ┌──────────┐   ┌──────────┐
    │Question  │   │Evaluator │   │Follow-up │
    │Generator │   │  Agent   │   │  Agent   │
    └──────────┘   └──────────┘   └──────────┘
           │              │              │
    ┌──────────────────────────────────────────┐
    │         IBM watsonx.ai (LLM)             │
    └──────────────────────────────────────────┘
```

### Technology Stack

**Backend**:
- Python 3.9+ with FastAPI
- IBM watsonx.ai (Granite 13B Chat v2)
- IBM Cloudant (NoSQL Database)
- Pydantic for data validation

**Frontend**:
- React 18 with Vite
- Material-UI components
- Axios for API calls
- React Router for navigation

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+
- IBM Cloud account with:
  - watsonx.ai instance
  - Cloudant database

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd viva-examiner
   ```

2. **Setup Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Setup Frontend**
   ```bash
   cd frontend
   npm install
   ```

4. **Configure Environment**
   
   Create `backend/.env`:
   ```bash
   WATSONX_API_KEY=your_api_key
   WATSONX_PROJECT_ID=your_project_id
   WATSONX_URL=https://us-south.ml.cloud.ibm.com
   WATSONX_MODEL=ibm/granite-13b-chat-v2
   
   CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
   CLOUDANT_API_KEY=your_cloudant_key
   CLOUDANT_USERNAME=your_username
   ```
   
   Create `frontend/.env`:
   ```bash
   VITE_API_BASE_URL=http://localhost:8000/api/v1
   ```

5. **Run the Application**
   
   Terminal 1 (Backend):
   ```bash
   cd backend
   python main.py
   ```
   
   Terminal 2 (Frontend):
   ```bash
   cd frontend
   npm run dev
   ```

6. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

---

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Step-by-step implementation guide
- **[TECHNICAL_SPEC.md](TECHNICAL_SPEC.md)** - Detailed technical specification
- **[docs/IBM_SETUP.md](docs/IBM_SETUP.md)** - IBM services setup guide
- **[AGENT_PLAN.md](AGENT_PLAN.md)** - Original project plan

---

## 🎮 Usage

### For Faculty

1. Navigate to the Faculty Panel
2. Enter student details:
   - Student Name
   - Student ID
   - Select Topic (e.g., Database Management Systems)
   - Choose Difficulty Level (Easy/Medium/Hard)
3. Click "Start Viva Session"
4. Share the session link with the student

### For Students

1. Open the session link
2. Read the question carefully
3. Type your answer in the text area
4. Click "Submit Answer"
5. Review the evaluation and feedback
6. Continue with follow-up questions
7. View final results after completing all questions

### Results

The system provides:
- **Final Score**: Weighted average of all answers (0-10)
- **Detailed Feedback**: For each question-answer pair
- **Missing Points**: Areas for improvement
- **Complete Transcript**: Full conversation record

---

## 🧠 How It Works

### 1. Question Generation
The Question Generator Agent creates contextually relevant questions based on:
- Selected topic
- Difficulty level
- Previous questions (to avoid repetition)

### 2. Answer Evaluation
The Evaluator Agent assesses answers on:
- **Concept Correctness** (40%)
- **Completeness** (30%)
- **Clarity** (30%)

Provides:
- Score (0-10)
- Constructive feedback
- Missing key points

### 3. Adaptive Follow-up
The Follow-up Agent generates next questions based on performance:
- **Score ≥ 8**: Increase difficulty
- **Score ≤ 4**: Decrease difficulty
- **Score 5-7**: Maintain difficulty

### 4. Session Management
The Session Controller orchestrates:
- Session initialization
- Question-answer flow
- Evaluation coordination
- Final score calculation
- Results generation

---

## 🎯 Features

### Core Features
- ✅ Multi-agent architecture
- ✅ Adaptive difficulty adjustment
- ✅ Real-time answer evaluation
- ✅ Detailed feedback generation
- ✅ Session persistence
- ✅ Complete transcript generation

### Technical Features
- ✅ RESTful API design
- ✅ Async/await operations
- ✅ Type-safe data models
- ✅ Error handling
- ✅ CORS support
- ✅ Environment-based configuration

### Optimization Features
- ✅ Credit-optimized prompts
- ✅ Question caching capability
- ✅ Efficient token usage
- ✅ Session limits (max 5 questions)
- ✅ Structured response parsing

---

## 📊 API Endpoints

### Sessions

**Create Session**
```http
POST /api/v1/sessions
Content-Type: application/json

{
  "student_id": "S12345",
  "student_name": "John Doe",
  "topic": "Database Management Systems",
  "difficulty_level": "medium",
  "max_questions": 5
}
```

**Submit Answer**
```http
POST /api/v1/sessions/{session_id}/answers
Content-Type: application/json

{
  "question_id": "uuid",
  "answer_text": "Your answer here"
}
```

**Get Session**
```http
GET /api/v1/sessions/{session_id}
```

**Get Results**
```http
GET /api/v1/sessions/{session_id}/results
```

**Get Topics**
```http
GET /api/v1/topics
```

---

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Test Scenarios
1. **Correct Answer Path**: Student answers all correctly
2. **Partial Answer Path**: Student gives partial answers
3. **Wrong Answer Path**: Student struggles
4. **Empty Input**: Validation testing

### Manual Testing
```bash
# Test API health
curl http://localhost:8000/health

# Test question generation
curl -X POST http://localhost:8000/api/v1/sessions \
  -H "Content-Type: application/json" \
  -d '{"student_id":"TEST","student_name":"Test User","topic":"DBMS","difficulty_level":"medium"}'
```

---

## 💰 Credit Optimization

### Strategies Implemented
1. **Short Prompts**: Keep prompts under 200 tokens
2. **Structured Output**: Use formatted responses for easy parsing
3. **Session Limits**: Cap at 5 questions per session
4. **Model Selection**: Use Granite 13B (cost-effective)
5. **Question Caching**: Store generated questions (optional)
6. **Lazy Loading**: Generate questions on-demand

### Estimated Usage
- **Per Session**: ~5 questions × 3 API calls = 15 calls
- **Per Call**: ~200-300 tokens
- **Total per Session**: ~3000-4500 tokens

---

## 🎬 Demo Flow (3 Minutes)

### Minute 1: Introduction (0:00-1:00)
- Show architecture diagram
- Explain multi-agent system
- Highlight IBM technologies

### Minute 2: Live Demo (1:00-2:30)
1. **Faculty creates session** (15s)
2. **Student answers questions** (45s)
3. **Show adaptive difficulty** (30s)
4. **Display results** (30s)

### Minute 3: Technical Highlights (2:30-3:00)
- Multi-agent coordination
- Adaptive algorithm
- Real-time evaluation
- Credit optimization

---

## 📁 Project Structure

```
viva-examiner/
├── backend/
│   ├── agents/              # AI agents
│   │   ├── question_generator.py
│   │   ├── evaluator.py
│   │   ├── followup.py
│   │   └── session_controller.py
│   ├── models/              # Data models
│   │   └── session.py
│   ├── services/            # External services
│   │   ├── watsonx_service.py
│   │   └── database_service.py
│   ├── config/              # Configuration
│   │   └── settings.py
│   ├── main.py              # FastAPI app
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── FacultyPanel.jsx
│   │   │   ├── StudentPanel.jsx
│   │   │   └── ResultsPage.jsx
│   │   ├── services/        # API client
│   │   │   └── api.js
│   │   └── App.jsx
│   └── package.json
│
├── docs/
│   └── IBM_SETUP.md
│
├── tests/
│   ├── test_agents.py
│   └── test_api.py
│
├── README.md
├── QUICKSTART.md
├── TECHNICAL_SPEC.md
└── AGENT_PLAN.md
```

---

## 🔒 Security

- ✅ Environment variables for credentials
- ✅ No hardcoded secrets
- ✅ .gitignore for sensitive files
- ✅ IAM-based authentication
- ✅ CORS configuration
- ✅ Input validation

---

## 🐛 Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError`
```bash
# Solution: Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate
pip install -r requirements.txt
```

**Issue**: `Authentication failed`
```bash
# Solution: Check .env file
# Verify API keys are correct
# Ensure no extra spaces in values
```

### Frontend Issues

**Issue**: `CORS error`
```bash
# Solution: Check backend CORS_ORIGINS setting
# Ensure frontend URL is included
```

**Issue**: `API connection failed`
```bash
# Solution: Verify backend is running
# Check VITE_API_BASE_URL in frontend/.env
```

### Database Issues

**Issue**: `Cloudant connection failed`
```bash
# Solution: Verify Cloudant credentials
# Check if databases are created
# Test connection with test script
```

---

## 🤝 Contributing

This is a hackathon project. For improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📄 License

MIT License - see LICENSE file for details

---

## 👥 Team

Built for IBM Bob Dev Day Hackathon

---

## 🙏 Acknowledgments

- IBM watsonx.ai for LLM capabilities
- IBM Cloudant for database services
- IBM Bob for development assistance
- FastAPI for the excellent web framework
- React team for the frontend library

---

## 📞 Support

For issues or questions:
- Check [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md)
- Review [docs/IBM_SETUP.md](docs/IBM_SETUP.md)
- See [QUICKSTART.md](QUICKSTART.md)

---

## 🎯 Success Criteria

- [x] Working viva session flow
- [x] Adaptive questioning implemented
- [x] Real-time evaluation working
- [x] Results with transcript
- [x] Demo-ready in 3 minutes
- [x] Credit-optimized
- [x] IBM services integrated

---

**Built with ❤️ using IBM watsonx.ai and Bob**

🚀 Ready for Demo!


# IBM watsonx.ai
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-3-8b-instruct

# IBM Cloudant
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key
CLOUDANT_USERNAME=your_username

PS