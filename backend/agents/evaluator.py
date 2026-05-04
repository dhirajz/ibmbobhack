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

# Made with Bob
