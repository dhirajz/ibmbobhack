# 🎯 Technical Implementation Specification
## AI-Powered Adaptive Viva Examiner

**Hackathon**: IBM Bob Dev Day  
**Stack**: React + Python FastAPI + IBM watsonx.ai + Cloudant  
**Approach**: Text-first MVP, Voice as optional enhancement

---

## 📋 Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Technology Stack](#technology-stack)
3. [Project Structure](#project-structure)
4. [IBM Services Setup](#ibm-services-setup)
5. [Data Models](#data-models)
6. [Agent Implementation Details](#agent-implementation-details)
7. [API Endpoints](#api-endpoints)
8. [Frontend Components](#frontend-components)
9. [Implementation Phases](#implementation-phases)
10. [Testing Strategy](#testing-strategy)
11. [Demo Script](#demo-script)

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │Faculty Panel │  │Student Panel │  │Results Page  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            │
                    REST API (FastAPI)
                            │
┌─────────────────────────────────────────────────────────────┐
│                   Backend Services                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Session Controller Agent                    │  │
│  │  (Orchestrates the entire viva workflow)             │  │
│  └──────────────────────────────────────────────────────┘  │
│           │              │              │                   │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐          │
│  │ Question   │  │ Evaluator  │  │ Follow-up  │          │
│  │ Generator  │  │   Agent    │  │   Agent    │          │
│  └────────────┘  └────────────┘  └────────────┘          │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┴───────────────────┐
        │                                       │
┌───────────────┐                    ┌──────────────────┐
│ IBM watsonx.ai│                    │ IBM Cloudant DB  │
│  (LLM API)    │                    │  (NoSQL Store)   │
└───────────────┘                    └──────────────────┘
```

---

## 🛠️ Technology Stack

### Backend
- **Framework**: Python 3.9+ with FastAPI
- **AI Integration**: IBM watsonx.ai SDK
- **Database**: IBM Cloudant (CouchDB-based)
- **Dependencies**:
  - `fastapi` - Web framework
  - `uvicorn` - ASGI server
  - `pydantic` - Data validation
  - `ibm-watson` - IBM Watson SDK
  - `ibm-cloud-sdk-core` - IBM Cloud authentication
  - `cloudant` - Cloudant database client
  - `python-dotenv` - Environment variables
  - `httpx` - Async HTTP client

### Frontend
- **Framework**: React 18+ with Vite
- **UI Library**: Material-UI (MUI) or Tailwind CSS
- **State Management**: React Context API / Zustand
- **HTTP Client**: Axios
- **Dependencies**:
  - `react` & `react-dom`
  - `react-router-dom` - Routing
  - `axios` - API calls
  - `@mui/material` - UI components
  - `react-markdown` - Render formatted feedback

### Optional Voice Enhancement
- **Speech-to-Text**: IBM Watson Speech to Text
- **Text-to-Speech**: IBM Watson Text to Speech
- **Browser API**: Web Speech API (fallback)

---

## 📁 Project Structure

```
viva-examiner/
├── backend/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── question_generator.py    # Question Generator Agent
│   │   ├── evaluator.py             # Evaluator Agent
│   │   ├── followup.py              # Follow-up Agent
│   │   └── session_controller.py    # Session Controller Agent
│   ├── models/
│   │   ├── __init__.py
│   │   ├── session.py               # Viva Session model
│   │   ├── question.py              # Question model
│   │   └── evaluation.py            # Evaluation model
│   ├── services/
│   │   ├── __init__.py
│   │   ├── watsonx_service.py       # IBM watsonx.ai integration
│   │   └── database_service.py      # Cloudant DB operations
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py                # API endpoints
│   │   └── dependencies.py          # Dependency injection
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py              # Configuration management
│   ├── main.py                      # FastAPI application entry
│   ├── requirements.txt             # Python dependencies
│   └── .env.example                 # Environment variables template
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── FacultyPanel.jsx     # Faculty interface
│   │   │   ├── StudentPanel.jsx     # Student interface
│   │   │   ├── ResultsPage.jsx      # Results display
│   │   │   ├── QuestionCard.jsx     # Question display component
│   │   │   └── AnswerInput.jsx      # Answer input component
│   │   ├── services/
│   │   │   └── api.js               # API client
│   │   ├── context/
│   │   │   └── SessionContext.jsx   # Session state management
│   │   ├── App.jsx                  # Main app component
│   │   ├── main.jsx                 # Entry point
│   │   └── index.css                # Global styles
│   ├── package.json
│   ├── vite.config.js
│   └── .env.example
│
├── docs/
│   ├── IBM_SETUP.md                 # IBM services setup guide
│   ├── API_DOCUMENTATION.md         # API reference
│   └── DEMO_SCRIPT.md               # Demo presentation script
│
├── tests/
│   ├── test_agents.py               # Agent unit tests
│   └── test_api.py                  # API integration tests
│
├── README.md                        # Project documentation
├── AGENT_PLAN.md                    # Original plan (existing)
└── TECHNICAL_SPEC.md                # This file
```

---

## 🔧 IBM Services Setup

### 1. IBM watsonx.ai Setup

**Steps**:
1. Go to [IBM Cloud Console](https://cloud.ibm.com/)
2. Create an IBM Cloud account (if not exists)
3. Navigate to **Catalog** → **AI / Machine Learning** → **watsonx.ai**
4. Create a new watsonx.ai instance
5. Note down:
   - API Key
   - Project ID
   - Service URL (e.g., `https://us-south.ml.cloud.ibm.com`)

**Environment Variables**:
```bash
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2  # or meta-llama/llama-2-70b-chat
```

### 2. IBM Cloudant Setup

**Steps**:
1. In IBM Cloud Console, go to **Catalog** → **Databases** → **Cloudant**
2. Create a new Cloudant instance
3. Create credentials with **Manager** role
4. Note down:
   - URL (e.g., `https://your-instance.cloudantnosqldb.appdomain.cloud`)
   - API Key
   - Username

**Environment Variables**:
```bash
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key
CLOUDANT_USERNAME=your_username
```

### 3. Database Initialization

**Create these databases in Cloudant**:
- `viva_sessions` - Store viva session data
- `viva_questions` - Cache generated questions
- `viva_results` - Store final results and transcripts

---

## 📊 Data Models

### 1. Viva Session Model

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
    CANCELLED = "cancelled"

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
    missing_points: List[str]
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
```

### 2. API Request/Response Models

```python
class CreateSessionRequest(BaseModel):
    student_id: str
    student_name: str
    topic: str
    difficulty_level: DifficultyLevel = DifficultyLevel.MEDIUM
    max_questions: int = Field(default=5, ge=3, le=5)

class SubmitAnswerRequest(BaseModel):
    session_id: str
    question_id: str
    answer_text: str

class SessionResponse(BaseModel):
    session_id: str
    status: SessionStatus
    current_question: Optional[Question]
    questions_completed: int
    total_questions: int
```

---

## 🤖 Agent Implementation Details

### 1. Question Generator Agent

**File**: `backend/agents/question_generator.py`

**Responsibilities**:
- Generate initial viva questions based on topic and difficulty
- Ensure questions test conceptual understanding
- Return structured question data

**Implementation**:
```python
class QuestionGeneratorAgent:
    def __init__(self, watsonx_service):
        self.watsonx = watsonx_service
        
    async def generate_question(
        self, 
        topic: str, 
        difficulty: DifficultyLevel,
        previous_questions: List[str] = []
    ) -> Question:
        """Generate a new viva question"""
        
        prompt = self._build_prompt(topic, difficulty, previous_questions)
        response = await self.watsonx.generate(prompt)
        
        return Question(
            question_id=generate_uuid(),
            question_text=response.strip(),
            difficulty=difficulty,
            concept_tag=topic,
            asked_at=datetime.utcnow()
        )
    
    def _build_prompt(self, topic, difficulty, previous_questions):
        context = ""
        if previous_questions:
            context = f"\nAvoid repeating these questions:\n" + \
                     "\n".join(f"- {q}" for q in previous_questions)
        
        return f"""Generate a viva voce question for undergraduate students.

Topic: {topic}
Difficulty: {difficulty}
{context}

Requirements:
- Test conceptual understanding, not just memorization
- Be clear and specific
- Suitable for oral examination
- One question only

Question:"""
```

**Prompt Optimization**:
- Keep prompts concise (< 200 tokens)
- Use clear instructions
- Avoid unnecessary context

---

### 2. Evaluator Agent

**File**: `backend/agents/evaluator.py`

**Responsibilities**:
- Evaluate student answers against questions
- Provide score (0-10) and detailed feedback
- Identify missing points

**Implementation**:
```python
class EvaluatorAgent:
    def __init__(self, watsonx_service):
        self.watsonx = watsonx_service
    
    async def evaluate_answer(
        self,
        question: str,
        answer: str
    ) -> Evaluation:
        """Evaluate a student's answer"""
        
        prompt = self._build_evaluation_prompt(question, answer)
        response = await self.watsonx.generate(prompt)
        
        # Parse structured response
        parsed = self._parse_evaluation(response)
        
        return Evaluation(
            question_id=generate_uuid(),
            score=parsed['score'],
            feedback=parsed['feedback'],
            missing_points=parsed['missing_points'],
            evaluated_at=datetime.utcnow()
        )
    
    def _build_evaluation_prompt(self, question, answer):
        return f"""Evaluate this student's answer to a viva question.

Question: {question}

Student's Answer: {answer}

Evaluation Criteria:
1. Concept correctness (40%)
2. Completeness (30%)
3. Clarity of explanation (30%)

Provide evaluation in this format:
SCORE: [0-10]
FEEDBACK: [2-3 sentences of constructive feedback]
MISSING: [Comma-separated list of missing key points, or "None"]

Evaluation:"""
    
    def _parse_evaluation(self, response: str) -> dict:
        """Parse structured evaluation response"""
        lines = response.strip().split('\n')
        result = {
            'score': 5.0,
            'feedback': '',
            'missing_points': []
        }
        
        for line in lines:
            if line.startswith('SCORE:'):
                try:
                    result['score'] = float(line.split(':')[1].strip())
                except:
                    pass
            elif line.startswith('FEEDBACK:'):
                result['feedback'] = line.split(':', 1)[1].strip()
            elif line.startswith('MISSING:'):
                missing = line.split(':', 1)[1].strip()
                if missing.lower() != 'none':
                    result['missing_points'] = [
                        p.strip() for p in missing.split(',')
                    ]
        
        return result
```

---

### 3. Follow-up Agent

**File**: `backend/agents/followup.py`

**Responsibilities**:
- Generate adaptive follow-up questions based on performance
- Adjust difficulty based on score
- Maintain conversation flow

**Implementation**:
```python
class FollowupAgent:
    def __init__(self, watsonx_service):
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
        
        # Determine next difficulty
        next_difficulty = self._adjust_difficulty(score, current_difficulty)
        
        prompt = self._build_followup_prompt(
            topic, previous_question, answer, score, next_difficulty
        )
        
        response = await self.watsonx.generate(prompt)
        
        return Question(
            question_id=generate_uuid(),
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
            # Excellent answer - increase difficulty
            if current == DifficultyLevel.EASY:
                return DifficultyLevel.MEDIUM
            elif current == DifficultyLevel.MEDIUM:
                return DifficultyLevel.HARD
            return DifficultyLevel.HARD
        
        elif score <= 4.0:
            # Poor answer - decrease difficulty
            if current == DifficultyLevel.HARD:
                return DifficultyLevel.MEDIUM
            elif current == DifficultyLevel.MEDIUM:
                return DifficultyLevel.EASY
            return DifficultyLevel.EASY
        
        else:
            # Average answer - maintain difficulty
            return current
    
    def _build_followup_prompt(
        self, topic, prev_q, answer, score, difficulty
    ):
        strategy = ""
        if score >= 8.0:
            strategy = "The student answered well. Ask a more challenging question that builds on this concept."
        elif score <= 4.0:
            strategy = "The student struggled. Ask a simpler question to clarify basic concepts."
        else:
            strategy = "The student has partial understanding. Probe deeper into the same concept."
        
        return f"""Generate a follow-up viva question based on the student's performance.

Topic: {topic}
Previous Question: {prev_q}
Student's Answer: {answer}
Score: {score}/10
Next Difficulty: {difficulty}

Strategy: {strategy}

Generate ONE follow-up question that:
- Relates to the topic
- Matches the difficulty level
- Tests understanding naturally

Question:"""
```

---

### 4. Session Controller Agent

**File**: `backend/agents/session_controller.py`

**Responsibilities**:
- Orchestrate the entire viva workflow
- Manage session state
- Coordinate between agents
- Calculate final scores

**Implementation**:
```python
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
        """Initialize a new viva session"""
        
        session = VivaSession(
            session_id=generate_uuid(),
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
        
        # Save to database
        await self.db.save_session(session)
        
        return session
    
    async def process_answer(
        self,
        session_id: str,
        question_id: str,
        answer_text: str
    ) -> dict:
        """Process student answer and generate next question"""
        
        # Load session
        session = await self.db.get_session(session_id)
        
        # Find the question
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
        
        # Evaluate answer
        evaluation = await self.evaluator_agent.evaluate_answer(
            question.question_text,
            answer_text
        )
        evaluation.question_id = question_id
        session.evaluations.append(evaluation)
        
        # Check if session should continue
        max_questions = 5
        questions_completed = len(session.answers)
        
        next_question = None
        if questions_completed < max_questions:
            # Generate follow-up question
            next_question = await self.followup_agent.generate_followup(
                topic=session.topic,
                previous_question=question.question_text,
                answer=answer_text,
                score=evaluation.score,
                current_difficulty=question.difficulty
            )
            session.questions.append(next_question)
        else:
            # Session complete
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
    
    def _calculate_final_score(
        self, 
        evaluations: List[Evaluation]
    ) -> float:
        """Calculate weighted final score"""
        if not evaluations:
            return 0.0
        
        total_score = sum(e.score for e in evaluations)
        return round(total_score / len(evaluations), 2)
    
    async def get_session_results(self, session_id: str) -> dict:
        """Get complete session results"""
        session = await self.db.get_session(session_id)
        
        return {
            'session_id': session.session_id,
            'student_name': session.student_name,
            'topic': session.topic,
            'final_score': session.final_score,
            'questions_answered': len(session.answers),
            'transcript': self._build_transcript(session),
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
    
    def _build_transcript(self, session: VivaSession) -> str:
        """Build formatted transcript"""
        lines = [
            f"Viva Examination Transcript",
            f"Student: {session.student_name}",
            f"Topic: {session.topic}",
            f"Date: {session.created_at.strftime('%Y-%m-%d %H:%M')}",
            f"\n{'='*60}\n"
        ]
        
        for i, (q, a, e) in enumerate(
            zip(session.questions, session.answers, session.evaluations),
            1
        ):
            lines.extend([
                f"\nQuestion {i}:",
                f"Q: {q.question_text}",
                f"\nStudent's Answer:",
                f"A: {a.answer_text}",
                f"\nEvaluation:",
                f"Score: {e.score}/10",
                f"Feedback: {e.feedback}",
                f"\n{'-'*60}"
            ])
        
        lines.extend([
            f"\n{'='*60}",
            f"Final Score: {session.final_score}/10"
        ])
        
        return '\n'.join(lines)
```

---

## 🌐 API Endpoints

**File**: `backend/api/routes.py`

### Session Management

```python
from fastapi import APIRouter, HTTPException, Depends
from typing import List

router = APIRouter(prefix="/api/v1", tags=["viva"])

@router.post("/sessions", response_model=SessionResponse)
async def create_session(
    request: CreateSessionRequest,
    controller: SessionController = Depends(get_controller)
):
    """Create a new viva session"""
    session = await controller.start_session(
        student_id=request.student_id,
        student_name=request.student_name,
        topic=request.topic,
        difficulty=request.difficulty_level,
        max_questions=request.max_questions
    )
    
    return SessionResponse(
        session_id=session.session_id,
        status=session.status,
        current_question=session.questions[0] if session.questions else None,
        questions_completed=0,
        total_questions=request.max_questions
    )

@router.post("/sessions/{session_id}/answers")
async def submit_answer(
    session_id: str,
    request: SubmitAnswerRequest,
    controller: SessionController = Depends(get_controller)
):
    """Submit an answer and get evaluation + next question"""
    try:
        result = await controller.process_answer(
            session_id=session_id,
            question_id=request.question_id,
            answer_text=request.answer_text
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/sessions/{session_id}")
async def get_session(
    session_id: str,
    db: DatabaseService = Depends(get_db)
):
    """Get session details"""
    session = await db.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.get("/sessions/{session_id}/results")
async def get_results(
    session_id: str,
    controller: SessionController = Depends(get_controller)
):
    """Get complete session results"""
    return await controller.get_session_results(session_id)

@router.get("/topics")
async def get_available_topics():
    """Get list of available topics"""
    return {
        "topics": [
            "Database Management Systems",
            "Operating Systems",
            "Data Structures and Algorithms",
            "Computer Networks",
            "Software Engineering",
            "Object-Oriented Programming",
            "Web Development",
            "Machine Learning Basics"
        ]
    }
```

---

## 🎨 Frontend Components

### 1. Faculty Panel Component

**File**: `frontend/src/components/FacultyPanel.jsx`

```jsx
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { createSession } from '../services/api';

export default function FacultyPanel() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    studentName: '',
    studentId: '',
    topic: '',
    difficulty: 'medium',
    maxQuestions: 5
  });
  const [loading, setLoading] = useState(false);

  const topics = [
    'Database Management Systems',
    'Operating Systems',
    'Data Structures and Algorithms',
    'Computer Networks',
    'Software Engineering'
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      const session = await createSession(formData);
      navigate(`/student/${session.session_id}`);
    } catch (error) {
      alert('Failed to create session: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="faculty-panel">
      <h1>Create Viva Session</h1>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Student Name"
          value={formData.studentName}
          onChange={(e) => setFormData({...formData, studentName: e.target.value})}
          required
        />
        
        <input
          type="text"
          placeholder="Student ID"
          value={formData.studentId}
          onChange={(e) => setFormData({...formData, studentId: e.target.value})}
          required
        />
        
        <select
          value={formData.topic}
          onChange={(e) => setFormData({...formData, topic: e.target.value})}
          required
        >
          <option value="">Select Topic</option>
          {topics.map(topic => (
            <option key={topic} value={topic}>{topic}</option>
          ))}
        </select>
        
        <select
          value={formData.difficulty}
          onChange={(e) => setFormData({...formData, difficulty: e.target.value})}
        >
          <option value="easy">Easy</option>
          <option value="medium">Medium</option>
          <option value="hard">Hard</option>
        </select>
        
        <button type="submit" disabled={loading}>
          {loading ? 'Creating...' : 'Start Viva Session'}
        </button>
      </form>
    </div>
  );
}
```

### 2. Student Panel Component

**File**: `frontend/src/components/StudentPanel.jsx`

```jsx
import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getSession, submitAnswer } from '../services/api';

export default function StudentPanel() {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const [session, setSession] = useState(null);
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);
  const [evaluation, setEvaluation] = useState(null);

  useEffect(() => {
    loadSession();
  }, [sessionId]);

  const loadSession = async () => {
    try {
      const data = await getSession(sessionId);
      setSession(data);
      setCurrentQuestion(data.questions[data.answers.length]);
    } catch (error) {
      alert('Failed to load session');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!answer.trim()) return;
    
    setLoading(true);
    try {
      const result = await submitAnswer(sessionId, {
        question_id: currentQuestion.question_id,
        answer_text: answer
      });
      
      setEvaluation(result.evaluation);
      
      if (result.session_complete) {
        setTimeout(() => {
          navigate(`/results/${sessionId}`);
        }, 3000);
      } else {
        setTimeout(() => {
          setCurrentQuestion(result.next_question);
          setAnswer('');
          setEvaluation(null);
        }, 5000);
      }
    } catch (error) {
      alert('Failed to submit answer');
    } finally {
      setLoading(false);
    }
  };

  if (!session || !currentQuestion) {
    return <div>Loading...</div>;
  }

  return (
    <div className="student-panel">
      <div className="session-info">
        <h2>{session.topic}</h2>
        <p>Question {session.answers.length + 1} of 5</p>
      </div>

      <div className="question-card">
        <h3>Question:</h3>
        <p>{currentQuestion.question_text}</p>
      </div>

      {!evaluation ? (
        <form onSubmit={handleSubmit}>
          <textarea
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            placeholder="Type your answer here..."
            rows={6}
            disabled={loading}
          />
          <button type="submit" disabled={loading || !answer.trim()}>
            {loading ? 'Submitting...' : 'Submit Answer'}
          </button>
        </form>
      ) : (
        <div className="evaluation-card">
          <h3>Evaluation</h3>
          <p className="score">Score: {evaluation.score}/10</p>
          <p className="feedback">{evaluation.feedback}</p>
          {evaluation.missing_points.length > 0 && (
            <div className="missing-points">
              <h4>Missing Points:</h4>
              <ul>
                {evaluation.missing_points.map((point, i) => (
                  <li key={i}>{point}</li>
                ))}
              </ul>
            </div>
          )}
          <p className="next-info">
            {session.answers.length >= 4 
              ? 'Preparing final results...' 
              : 'Next question coming up...'}
          </p>
        </div>
      )}
    </div>
  );
}
```

### 3. Results Page Component

**File**: `frontend/src/components/ResultsPage.jsx`

```jsx
import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { getResults } from '../services/api';

export default function ResultsPage() {
  const { sessionId } = useParams();
  const [results, setResults] = useState(null);

  useEffect(() => {
    loadResults();
  }, [sessionId]);

  const loadResults = async () => {
    try {
      const data = await getResults(sessionId);
      setResults(data);
    } catch (error) {
      alert('Failed to load results');
    }
  };

  if (!results) {
    return <div>Loading results...</div>;
  }

  const getGrade = (score) => {
    if (score >= 9) return 'A+';
    if (score >= 8) return 'A';
    if (score >= 7) return 'B+';
    if (score >= 6) return 'B';
    if (score >= 5) return 'C';
    return 'D';
  };

  return (
    <div className="results-page">
      <div className="results-header">
        <h1>Viva Examination Results</h1>
        <div className="final-score">
          <h2>{results.final_score}/10</h2>
          <p className="grade">Grade: {getGrade(results.final_score)}</p>
        </div>
      </div>

      <div className="student-info">
        <p><strong>Student:</strong> {results.student_name}</p>
        <p><strong>Topic:</strong> {results.topic}</p>
        <p><strong>Questions Answered:</strong> {results.questions_answered}</p>
      </div>

      <div className="detailed-feedback">
        <h3>Detailed Feedback</h3>
        {results.detailed_feedback.map((item, index) => (
          <div key={index} className="feedback-item">
            <h4>Question {index + 1}</h4>
            <p className="question"><strong>Q:</strong> {item.question}</p>
            <p className="answer"><strong>Your Answer:</strong> {item.answer}</p>
            <div className="evaluation">
              <p className="score">Score: {item.score}/10</p>
              <p className="feedback">{item.feedback}</p>
              {item.missing_points.length > 0 && (
                <div className="missing">
                  <strong>Areas for Improvement:</strong>
                  <ul>
                    {item.missing_points.map((point, i) => (
                      <li key={i}>{point}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>

      <div className="transcript">
        <h3>Full Transcript</h3>
        <pre>{results.transcript}</pre>
      </div>

      <button onClick={() => window.print()}>
        Print Results
      </button>
    </div>
  );
}
```

---

## 📅 Implementation Phases

### Phase 1: Foundation (Days 1-2)
- [ ] Setup project structure
- [ ] Configure IBM watsonx.ai and Cloudant
- [ ] Implement data models
- [ ] Create basic FastAPI server
- [ ] Setup React frontend with routing

### Phase 2: Core Agents (Days 3-4)
- [ ] Implement Question Generator Agent
- [ ] Implement Evaluator Agent
- [ ] Implement Follow-up Agent
- [ ] Implement Session Controller
- [ ] Test agent interactions

### Phase 3: API & Integration (Day 5)
- [ ] Create all API endpoints
- [ ] Integrate agents with API
- [ ] Connect Cloudant database
- [ ] Test end-to-end flow

### Phase 4: Frontend (Days 6-7)
- [ ] Build Faculty Panel
- [ ] Build Student Panel
- [ ] Build Results Page
- [ ] Add styling and UX polish

### Phase 5: Testing & Demo (Day 8)
- [ ] Comprehensive testing
- [ ] Bug fixes
- [ ] Demo preparation
- [ ] Documentation

---

## 🧪 Testing Strategy

### Unit Tests
```python
# tests/test_agents.py
import pytest
from agents.question_generator import QuestionGeneratorAgent
from agents.evaluator import EvaluatorAgent

@pytest.mark.asyncio
async def test_question_generation():
    agent = QuestionGeneratorAgent(mock_watsonx)
    question = await agent.generate_question("DBMS", "medium")
    assert question.question_text
    assert question.difficulty == "medium"

@pytest.mark.asyncio
async def test_answer_evaluation():
    agent = EvaluatorAgent(mock_watsonx)
    eval = await agent.evaluate_answer(
        "What is normalization?",
        "Normalization is organizing data to reduce redundancy"
    )
    assert 0 <= eval.score <= 10
    assert eval.feedback
```

### Integration Tests
- Test complete viva session flow
- Test adaptive difficulty adjustment
- Test database operations
- Test API endpoints

### Manual Testing Scenarios
1. **Correct Answer Path**: Student answers all questions correctly
2. **Partial Answer Path**: Student gives partial answers
3. **Wrong Answer Path**: Student struggles with questions
4. **Empty Input**: Test validation and error handling

---

## 🎬 Demo Script (3 Minutes)

### Minute 1: Introduction & Setup (0:00-1:00)
**Narration**: "Welcome to our AI-Powered Adaptive Viva Examiner, built using IBM watsonx.ai and Bob. This system conducts intelligent oral examinations that adapt to student performance in real-time."

**Actions**:
- Show architecture diagram
- Highlight multi-agent system
- Mention IBM technologies used

### Minute 2: Live Demo (1:00-2:30)
**Scene 1** (0:15): Faculty creates session
- Select topic: "Database Management Systems"
- Set difficulty: Medium
- Start session

**Scene 2** (0:30): Student answers questions
- Show first question
- Submit answer
- Display evaluation with score and feedback

**Scene 3** (0:30): Adaptive questioning
- Show how difficulty adjusts based on performance
- Demonstrate follow-up question generation

**Scene 4** (0:15): Final results
- Display final score
- Show detailed transcript
- Highlight feedback quality

### Minute 3: Technical Highlights & Conclusion (2:30-3:00)
**Highlights**:
- Multi-agent architecture
- Adaptive difficulty algorithm
- Real-time evaluation
- IBM watsonx.ai integration
- Credit optimization strategies

**Conclusion**: "This system demonstrates how AI agents can create personalized, adaptive learning experiences while optimizing resource usage."

---

## 💡 Credit Optimization Strategies

1. **Question Caching**: Cache generated questions by topic/difficulty
2. **Batch Processing**: Process multiple evaluations together when possible
3. **Prompt Optimization**: Keep prompts under 200 tokens
4. **Response Parsing**: Use structured output formats to minimize tokens
5. **Session Limits**: Cap at 5 questions per session
6. **Lazy Loading**: Only generate next question after answer submission
7. **Model Selection**: Use appropriate model size (Granite 13B vs Llama 70B)

---

## 📚 Additional Documentation

### Environment Variables Template

```bash
# .env.example

# IBM watsonx.ai Configuration
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2

# IBM Cloudant Configuration
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key
CLOUDANT_USERNAME=your_username

# Application Configuration
BACKEND_PORT=8000
FRONTEND_PORT=3000
CORS_ORIGINS=http://localhost:3000
MAX_QUESTIONS_PER_SESSION=5
SESSION_TIMEOUT_MINUTES=30
```

### Dependencies

**Backend** (`requirements.txt`):
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-dotenv==1.0.0
ibm-watson==7.0.1
ibm-cloud-sdk-core==3.18.0
cloudant==2.15.0
httpx==0.25.1
pytest==7.4.3
pytest-asyncio==0.21.1
```

**Frontend** (`package.json`):
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "axios": "^1.6.2",
    "@mui/material": "^5.14.20",
    "@emotion/react": "^11.11.1",
    "@emotion/styled": "^11.11.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.0",
    "vite": "^5.0.0"
  }
}
```

---

## 🎯 Success Criteria

✅ **Functional Requirements**:
- [ ] Working viva session creation
- [ ] Adaptive question generation
- [ ] Real-time answer evaluation
- [ ] Follow-up questions based on performance
- [ ] Complete results with transcript

✅ **Technical Requirements**:
- [ ] Multi-agent architecture implemented
- [ ] IBM watsonx.ai integration working
- [ ] Cloudant database operational
- [ ] RESTful API functional
- [ ] React frontend responsive

✅ **Demo Requirements**:
- [ ] 3-minute demo prepared
- [ ] All features demonstrated
- [ ] IBM Bob usage documented
- [ ] Credit optimization implemented

---

## 🚀 Next Steps

1. Review this technical specification
2. Confirm IBM service access
3. Begin Phase 1 implementation
4. Set up development environment
5. Start building!

---

**Document Version**: 1.0  
**Last Updated**: 2026-05-03  
**Status**: Ready for Implementation