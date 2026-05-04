from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from models.session import CreateSessionRequest, SubmitAnswerRequest
from agents import (
    QuestionGeneratorAgent,
    EvaluatorAgent,
    FollowupAgent,
    SessionController
)
from services import WatsonxService, DatabaseService
from config.settings import settings
import uvicorn

# Initialize services
watsonx = WatsonxService()
db = DatabaseService()

# Initialize agents
question_agent = QuestionGeneratorAgent(watsonx)
evaluator_agent = EvaluatorAgent(watsonx)
followup_agent = FollowupAgent(watsonx)
controller = SessionController(question_agent, evaluator_agent, followup_agent, db)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler"""
    # Startup
    yield
    # Shutdown
    db.disconnect()


# Create FastAPI app with lifespan
app = FastAPI(
    title="Adaptive Viva Examiner API",
    description="AI-powered adaptive viva examination system",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Adaptive Viva Examiner API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Adaptive Viva Examiner"
    }


@app.post("/api/v1/sessions")
async def create_session(request: CreateSessionRequest):
    """
    Create a new viva session
    
    Args:
        request: Session creation request with student details and topic
        
    Returns:
        Session details with first question
    """
    try:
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
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create session: {str(e)}")


@app.post("/api/v1/sessions/{session_id}/answers")
async def submit_answer(session_id: str, request: SubmitAnswerRequest):
    """
    Submit an answer to a question
    
    Args:
        session_id: The session identifier
        request: Answer submission with question_id and answer_text
        
    Returns:
        Evaluation results and next question (if available)
    """
    try:
        result = await controller.process_answer(
            session_id=session_id,
            question_id=request.question_id,
            answer_text=request.answer_text
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process answer: {str(e)}")


@app.get("/api/v1/sessions/{session_id}")
async def get_session(session_id: str):
    """
    Get session details
    
    Args:
        session_id: The session identifier
        
    Returns:
        Complete session information
    """
    session = await db.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


@app.get("/api/v1/sessions/{session_id}/results")
async def get_results(session_id: str):
    """
    Get final results for a completed session
    
    Args:
        session_id: The session identifier
        
    Returns:
        Final score, feedback, and complete transcript
    """
    try:
        return await controller.get_session_results(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get results: {str(e)}")


@app.get("/api/v1/topics")
async def get_topics():
    """
    Get list of available topics for viva examination
    
    Returns:
        List of topics
    """
    return {
        "topics": [
            "Database Management Systems",
            "Operating Systems",
            "Data Structures and Algorithms",
            "Computer Networks",
            "Software Engineering",
            "Object-Oriented Programming",
            "Web Development",
            "Machine Learning",
            "Cloud Computing",
            "Cybersecurity"
        ]
    }


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.backend_port,
        log_level="info"
    )

# Made with Bob
