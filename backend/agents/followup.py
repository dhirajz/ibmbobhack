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

# Made with Bob
