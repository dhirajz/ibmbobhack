# 🚀 Quick Start Guide
## Build the Adaptive Viva Examiner in 8 Steps

This guide will help you build the project step-by-step. Follow along and you'll have a working system ready for demo!

---

## 📋 Prerequisites

Before starting, ensure you have:
- [ ] Python 3.9+ installed
- [ ] Node.js 18+ and npm installed
- [ ] Git installed
- [ ] IBM Cloud account with watsonx.ai and Cloudant setup (see [IBM_SETUP.md](docs/IBM_SETUP.md))
- [ ] Code editor (VS Code recommended)

---

## 🎯 Implementation Roadmap

```
Day 1-2: Foundation & Setup
Day 3-4: Core Agents
Day 5: API & Integration
Day 6-7: Frontend
Day 8: Testing & Demo
```

---

## Step 1: Project Setup (30 minutes)

### 1.1 Create Project Structure

```bash
# Create main project directory
mkdir viva-examiner
cd viva-examiner

# Create backend structure
mkdir -p backend/agents backend/models backend/services backend/api backend/config backend/tests

# Create frontend structure
mkdir -p frontend/src/components frontend/src/services frontend/src/context frontend/public

# Create docs directory
mkdir -p docs

# Create test directory
mkdir tests
```

### 1.2 Initialize Backend

```bash
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Create requirements.txt
cat > requirements.txt << EOF
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-dotenv==1.0.0
ibm-watson-machine-learning==1.0.335
ibm-cloud-sdk-core==3.18.0
cloudant==2.15.0
httpx==0.25.1
pytest==7.4.3
pytest-asyncio==0.21.1
python-multipart==0.0.6
EOF

# Install dependencies
pip install -r requirements.txt
```

### 1.3 Initialize Frontend

```bash
cd ../frontend

# Create React app with Vite
npm create vite@latest . -- --template react

# Install additional dependencies
npm install react-router-dom axios @mui/material @emotion/react @emotion/styled

# Install dev dependencies
npm install -D @vitejs/plugin-react
```

### 1.4 Create Environment Files

**Backend `.env`**:
```bash
cd ../backend
cat > .env << EOF
# IBM watsonx.ai
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2

# IBM Cloudant
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key
CLOUDANT_USERNAME=your_username

# App Config
BACKEND_PORT=8000
CORS_ORIGINS=http://localhost:3000
MAX_QUESTIONS_PER_SESSION=5
EOF
```

**Frontend `.env`**:
```bash
cd ../frontend
cat > .env << EOF
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Adaptive Viva Examiner
EOF
```

---

## Step 2: Backend Configuration (20 minutes)

### 2.1 Create Configuration Module

**File**: `backend/config/settings.py`

```python
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # IBM watsonx.ai
    watsonx_api_key: str
    watsonx_project_id: str
    watsonx_url: str = "https://us-south.ml.cloud.ibm.com"
    watsonx_model: str = "ibm/granite-13b-chat-v2"
    
    # IBM Cloudant
    cloudant_url: str
    cloudant_api_key: str
    cloudant_username: str
    
    # Application
    backend_port: int = 8000
    cors_origins: str = "http://localhost:3000"
    max_questions_per_session: int = 5
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
```

**File**: `backend/config/__init__.py`

```python
from .settings import settings

__all__ = ["settings"]
```

---

## Step 3: Data Models (30 minutes)

### 3.1 Create Base Models

**File**: `backend/models/session.py`

```python
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum

class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class SessionStatus(str, Enum):
    CREATED = "created"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class Question(BaseModel):
    question_id: str
    question_text: str
    difficulty: DifficultyLevel
    concept_tag: str
    asked_at: datetime

class Answer(BaseModel):
    question_id: str
    answer_text: str
    submitted_at: datetime

class Evaluation(BaseModel):
    question_id: str
    score: float = Field(ge=0, le=10)
    feedback: str
    missing_points: List[str] = []
    evaluated_at: datetime

class VivaSession(BaseModel):
    session_id: str
    student_id: str
    student_name: str
    topic: str
    difficulty_level: DifficultyLevel
    status: SessionStatus
    questions: List[Question] = []
    answers: List[Answer] = []
    evaluations: List[Evaluation] = []
    final_score: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None

class CreateSessionRequest(BaseModel):
    student_id: str
    student_name: str
    topic: str
    difficulty_level: DifficultyLevel = DifficultyLevel.MEDIUM
    max_questions: int = Field(default=5, ge=3, le=5)

class SubmitAnswerRequest(BaseModel):
    question_id: str
    answer_text: str
```

**File**: `backend/models/__init__.py`

```python
from .session import (
    DifficultyLevel,
    SessionStatus,
    Question,
    Answer,
    Evaluation,
    VivaSession,
    CreateSessionRequest,
    SubmitAnswerRequest
)

__all__ = [
    "DifficultyLevel",
    "SessionStatus",
    "Question",
    "Answer",
    "Evaluation",
    "VivaSession",
    "CreateSessionRequest",
    "SubmitAnswerRequest"
]
```

---

## Step 4: Services Layer (45 minutes)

### 4.1 watsonx.ai Service

**File**: `backend/services/watsonx_service.py`

```python
from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams
from config.settings import settings

class WatsonxService:
    def __init__(self):
        self.credentials = {
            "url": settings.watsonx_url,
            "apikey": settings.watsonx_api_key
        }
        self.project_id = settings.watsonx_project_id
        self.model_id = settings.watsonx_model
    
    async def generate(self, prompt: str, max_tokens: int = 300) -> str:
        """Generate text using watsonx.ai"""
        model = Model(
            model_id=self.model_id,
            params={
                GenParams.MAX_NEW_TOKENS: max_tokens,
                GenParams.TEMPERATURE: 0.7,
                GenParams.TOP_P: 1.0,
                GenParams.TOP_K: 50,
            },
            credentials=self.credentials,
            project_id=self.project_id
        )
        
        response = model.generate_text(prompt)
        return response.strip()
```

### 4.2 Database Service

**File**: `backend/services/database_service.py`

```python
from cloudant.client import Cloudant
from cloudant.error import CloudantException
from config.settings import settings
from models.session import VivaSession
from typing import Optional
import json

class DatabaseService:
    def __init__(self):
        self.client = None
        self.connect()
    
    def connect(self):
        """Connect to Cloudant"""
        self.client = Cloudant.iam(
            settings.cloudant_username,
            settings.cloudant_api_key,
            connect=True,
            url=settings.cloudant_url
        )
    
    async def save_session(self, session: VivaSession) -> bool:
        """Save or update a viva session"""
        try:
            db = self.client['viva_sessions']
            doc = session.model_dump(mode='json')
            doc['_id'] = session.session_id
            
            # Check if document exists
            if session.session_id in db:
                existing = db[session.session_id]
                doc['_rev'] = existing['_rev']
            
            db.create_document(doc)
            return True
        except CloudantException as e:
            print(f"Error saving session: {e}")
            return False
    
    async def get_session(self, session_id: str) -> Optional[VivaSession]:
        """Retrieve a viva session"""
        try:
            db = self.client['viva_sessions']
            doc = db[session_id]
            return VivaSession(**doc)
        except CloudantException:
            return None
    
    def disconnect(self):
        """Disconnect from Cloudant"""
        if self.client:
            self.client.disconnect()
```

**File**: `backend/services/__init__.py`

```python
from .watsonx_service import WatsonxService
from .database_service import DatabaseService

__all__ = ["WatsonxService", "DatabaseService"]
```

---

## Step 5: Implement Agents (2-3 hours)

### 5.1 Question Generator Agent

**File**: `backend/agents/question_generator.py`

```python
from services.watsonx_service import WatsonxService
from models.session import Question, DifficultyLevel
from datetime import datetime
import uuid

class QuestionGeneratorAgent:
    def __init__(self, watsonx_service: WatsonxService):
        self.watsonx = watsonx_service
    
    async def generate_question(
        self,
        topic: str,
        difficulty: DifficultyLevel,
        previous_questions: list = []
    ) -> Question:
        """Generate a new viva question"""
        prompt = self._build_prompt(topic, difficulty, previous_questions)
        response = await self.watsonx.generate(prompt, max_tokens=200)
        
        return Question(
            question_id=str(uuid.uuid4()),
            question_text=response.strip(),
            difficulty=difficulty,
            concept_tag=topic,
            asked_at=datetime.utcnow()
        )
    
    def _build_prompt(self, topic: str, difficulty: str, previous: list) -> str:
        context = ""
        if previous:
            context = f"\nAvoid these questions:\n" + "\n".join(f"- {q}" for q in previous[-3:])
        
        return f"""Generate a viva voce question for undergraduate students.

Topic: {topic}
Difficulty: {difficulty}
{context}

Requirements:
- Test conceptual understanding
- Be clear and specific
- Suitable for oral examination
- One question only

Question:"""
```

### 5.2 Evaluator Agent

**File**: `backend/agents/evaluator.py`

```python
from services.watsonx_service import WatsonxService
from models.session import Evaluation
from datetime import datetime
import re

class EvaluatorAgent:
    def __init__(self, watsonx_service: WatsonxService):
        self.watsonx = watsonx_service
    
    async def evaluate_answer(
        self,
        question: str,
        answer: str
    ) -> Evaluation:
        """Evaluate a student's answer"""
        prompt = self._build_prompt(question, answer)
        response = await self.watsonx.generate(prompt, max_tokens=250)
        parsed = self._parse_evaluation(response)
        
        return Evaluation(
            question_id="",  # Will be set by controller
            score=parsed['score'],
            feedback=parsed['feedback'],
            missing_points=parsed['missing_points'],
            evaluated_at=datetime.utcnow()
        )
    
    def _build_prompt(self, question: str, answer: str) -> str:
        return f"""Evaluate this student's answer.

Question: {question}

Student's Answer: {answer}

Criteria:
1. Concept correctness (40%)
2. Completeness (30%)
3. Clarity (30%)

Format:
SCORE: [0-10]
FEEDBACK: [2-3 sentences]
MISSING: [key points or "None"]

Evaluation:"""
    
    def _parse_evaluation(self, response: str) -> dict:
        """Parse structured evaluation"""
        result = {
            'score': 5.0,
            'feedback': 'Answer evaluated.',
            'missing_points': []
        }
        
        # Extract score
        score_match = re.search(r'SCORE:\s*(\d+(?:\.\d+)?)', response)
        if score_match:
            result['score'] = float(score_match.group(1))
        
        # Extract feedback
        feedback_match = re.search(r'FEEDBACK:\s*(.+?)(?=MISSING:|$)', response, re.DOTALL)
        if feedback_match:
            result['feedback'] = feedback_match.group(1).strip()
        
        # Extract missing points
        missing_match = re.search(r'MISSING:\s*(.+?)$', response, re.DOTALL)
        if missing_match:
            missing = missing_match.group(1).strip()
            if missing.lower() != 'none':
                result['missing_points'] = [p.strip() for p in missing.split(',')]
        
        return result
```

### 5.3 Follow-up Agent

**File**: `backend/agents/followup.py`

```python
from services.watsonx_service import WatsonxService
from models.session import Question, DifficultyLevel
from datetime import datetime
import uuid

class FollowupAgent:
    def __init__(self, watsonx_service: WatsonxService):
        self.watsonx = watsonx_service
    
    async def generate_followup(
        self,
        topic: str,
        previous_question: str,
        answer: str,
        score: float,
        current_difficulty: DifficultyLevel
    ) -> Question:
        """Generate adaptive follow-up question"""
        next_difficulty = self._adjust_difficulty(score, current_difficulty)
        prompt = self._build_prompt(
            topic, previous_question, answer, score, next_difficulty
        )
        response = await self.watsonx.generate(prompt, max_tokens=200)
        
        return Question(
            question_id=str(uuid.uuid4()),
            question_text=response.strip(),
            difficulty=next_difficulty,
            concept_tag=topic,
            asked_at=datetime.utcnow()
        )
    
    def _adjust_difficulty(
        self,
        score: float,
        current: DifficultyLevel
    ) -> DifficultyLevel:
        """Adaptive difficulty adjustment"""
        if score >= 8.0:
            if current == DifficultyLevel.EASY:
                return DifficultyLevel.MEDIUM
            elif current == DifficultyLevel.MEDIUM:
                return DifficultyLevel.HARD
            return DifficultyLevel.HARD
        elif score <= 4.0:
            if current == DifficultyLevel.HARD:
                return DifficultyLevel.MEDIUM
            elif current == DifficultyLevel.MEDIUM:
                return DifficultyLevel.EASY
            return DifficultyLevel.EASY
        return current
    
    def _build_prompt(
        self,
        topic: str,
        prev_q: str,
        answer: str,
        score: float,
        difficulty: str
    ) -> str:
        strategy = ""
        if score >= 8.0:
            strategy = "Student answered well. Ask a more challenging question."
        elif score <= 4.0:
            strategy = "Student struggled. Ask a simpler clarifying question."
        else:
            strategy = "Student has partial understanding. Probe deeper."
        
        return f"""Generate a follow-up viva question.

Topic: {topic}
Previous Question: {prev_q}
Student's Answer: {answer}
Score: {score}/10
Next Difficulty: {difficulty}

Strategy: {strategy}

Generate ONE follow-up question that relates to the topic and matches the difficulty.

Question:"""
```

### 5.4 Session Controller

**File**: `backend/agents/session_controller.py`

```python
from agents.question_generator import QuestionGeneratorAgent
from agents.evaluator import EvaluatorAgent
from agents.followup import FollowupAgent
from services.database_service import DatabaseService
from models.session import *
from datetime import datetime
import uuid

class SessionController:
    def __init__(
        self,
        question_agent: QuestionGeneratorAgent,
        evaluator_agent: EvaluatorAgent,
        followup_agent: FollowupAgent,
        db_service: DatabaseService
    ):
        self.question_agent = question_agent
        self.evaluator_agent = evaluator_agent
        self.followup_agent = followup_agent
        self.db = db_service
    
    async def start_session(
        self,
        student_id: str,
        student_name: str,
        topic: str,
        difficulty: DifficultyLevel,
        max_questions: int = 5
    ) -> VivaSession:
        """Initialize new viva session"""
        session = VivaSession(
            session_id=str(uuid.uuid4()),
            student_id=student_id,
            student_name=student_name,
            topic=topic,
            difficulty_level=difficulty,
            status=SessionStatus.CREATED,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        # Generate first question
        first_question = await self.question_agent.generate_question(
            topic, difficulty
        )
        session.questions.append(first_question)
        session.status = SessionStatus.IN_PROGRESS
        
        await self.db.save_session(session)
        return session
    
    async def process_answer(
        self,
        session_id: str,
        question_id: str,
        answer_text: str
    ) -> dict:
        """Process answer and generate next question"""
        session = await self.db.get_session(session_id)
        if not session:
            raise ValueError("Session not found")
        
        question = next(
            (q for q in session.questions if q.question_id == question_id),
            None
        )
        if not question:
            raise ValueError("Question not found")
        
        # Store answer
        answer = Answer(
            question_id=question_id,
            answer_text=answer_text,
            submitted_at=datetime.utcnow()
        )
        session.answers.append(answer)
        
        # Evaluate
        evaluation = await self.evaluator_agent.evaluate_answer(
            question.question_text,
            answer_text
        )
        evaluation.question_id = question_id
        session.evaluations.append(evaluation)
        
        # Check if continue
        max_questions = 5
        questions_completed = len(session.answers)
        
        next_question = None
        if questions_completed < max_questions:
            # Generate follow-up
            next_question = await self.followup_agent.generate_followup(
                topic=session.topic,
                previous_question=question.question_text,
                answer=answer_text,
                score=evaluation.score,
                current_difficulty=question.difficulty
            )
            session.questions.append(next_question)
        else:
            # Complete session
            session.status = SessionStatus.COMPLETED
            session.completed_at = datetime.utcnow()
            session.final_score = self._calculate_final_score(
                session.evaluations
            )
        
        session.updated_at = datetime.utcnow()
        await self.db.save_session(session)
        
        return {
            'evaluation': evaluation,
            'next_question': next_question,
            'session_complete': session.status == SessionStatus.COMPLETED,
            'final_score': session.final_score
        }
    
    def _calculate_final_score(self, evaluations: list) -> float:
        """Calculate weighted final score"""
        if not evaluations:
            return 0.0
        total = sum(e.score for e in evaluations)
        return round(total / len(evaluations), 2)
    
    async def get_session_results(self, session_id: str) -> dict:
        """Get complete results"""
        session = await self.db.get_session(session_id)
        if not session:
            raise ValueError("Session not found")
        
        return {
            'session_id': session.session_id,
            'student_name': session.student_name,
            'topic': session.topic,
            'final_score': session.final_score,
            'questions_answered': len(session.answers),
            'detailed_feedback': [
                {
                    'question': q.question_text,
                    'answer': a.answer_text,
                    'score': e.score,
                    'feedback': e.feedback,
                    'missing_points': e.missing_points
                }
                for q, a, e in zip(
                    session.questions,
                    session.answers,
                    session.evaluations
                )
            ]
        }
```

**File**: `backend/agents/__init__.py`

```python
from .question_generator import QuestionGeneratorAgent
from .evaluator import EvaluatorAgent
from .followup import FollowupAgent
from .session_controller import SessionController

__all__ = [
    "QuestionGeneratorAgent",
    "EvaluatorAgent",
    "FollowupAgent",
    "SessionController"
]
```

---

## Step 6: API Layer (1 hour)

**File**: `backend/main.py`

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models.session import CreateSessionRequest, SubmitAnswerRequest
from agents import *
from services import WatsonxService, DatabaseService
from config.settings import settings

app = FastAPI(title="Adaptive Viva Examiner API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
watsonx = WatsonxService()
db = DatabaseService()

# Initialize agents
question_agent = QuestionGeneratorAgent(watsonx)
evaluator_agent = EvaluatorAgent(watsonx)
followup_agent = FollowupAgent(watsonx)
controller = SessionController(question_agent, evaluator_agent, followup_agent, db)

@app.post("/api/v1/sessions")
async def create_session(request: CreateSessionRequest):
    """Create new viva session"""
    session = await controller.start_session(
        student_id=request.student_id,
        student_name=request.student_name,
        topic=request.topic,
        difficulty=request.difficulty_level,
        max_questions=request.max_questions
    )
    
    return {
        "session_id": session.session_id,
        "status": session.status,
        "current_question": session.questions[0] if session.questions else None,
        "questions_completed": 0,
        "total_questions": request.max_questions
    }

@app.post("/api/v1/sessions/{session_id}/answers")
async def submit_answer(session_id: str, request: SubmitAnswerRequest):
    """Submit answer"""
    try:
        result = await controller.process_answer(
            session_id=session_id,
            question_id=request.question_id,
            answer_text=request.answer_text
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/api/v1/sessions/{session_id}")
async def get_session(session_id: str):
    """Get session details"""
    session = await db.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@app.get("/api/v1/sessions/{session_id}/results")
async def get_results(session_id: str):
    """Get results"""
    try:
        return await controller.get_session_results(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/api/v1/topics")
async def get_topics():
    """Get available topics"""
    return {
        "topics": [
            "Database Management Systems",
            "Operating Systems",
            "Data Structures and Algorithms",
            "Computer Networks",
            "Software Engineering"
        ]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.backend_port)
```

---

## Step 7: Frontend (2-3 hours)

Due to length constraints, I'll provide the key files. The complete implementation is in TECHNICAL_SPEC.md.

**File**: `frontend/src/services/api.js`

```javascript
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const createSession = async (data) => {
  const response = await api.post('/sessions', data);
  return response.data;
};

export const submitAnswer = async (sessionId, data) => {
  const response = await api.post(`/sessions/${sessionId}/answers`, data);
  return response.data;
};

export const getSession = async (sessionId) => {
  const response = await api.get(`/sessions/${sessionId}`);
  return response.data;
};

export const getResults = async (sessionId) => {
  const response = await api.get(`/sessions/${sessionId}/results`);
  return response.data;
};

export const getTopics = async () => {
  const response = await api.get('/topics');
  return response.data;
};
```

---

## Step 8: Run & Test (30 minutes)

### 8.1 Start Backend

```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

Backend runs on: http://localhost:8000

### 8.2 Start Frontend

```bash
cd frontend
npm run dev
```

Frontend runs on: http://localhost:3000

### 8.3 Test the Flow

1. Open http://localhost:3000
2. Create a viva session
3. Answer questions
4. View results

---

## 🎉 You're Done!

Your Adaptive Viva Examiner is now running! 

### Next Steps:
1. Test all features
2. Refine prompts for better responses
3. Add styling
4. Prepare demo
5. Deploy (optional)

### Need Help?
- Check [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) for detailed implementation
- See [IBM_SETUP.md](docs/IBM_SETUP.md) for service configuration
- Review [AGENT_PLAN.md](AGENT_PLAN.md) for original requirements

**Good luck with your hackathon! 🚀**