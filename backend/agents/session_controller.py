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

# Made with Bob
