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

# Made with Bob
