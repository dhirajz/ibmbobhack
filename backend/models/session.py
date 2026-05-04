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

class SessionResponse(BaseModel):
    session_id: str
    status: SessionStatus
    current_question: Optional[Question]
    questions_completed: int
    total_questions: int

# Made with Bob
