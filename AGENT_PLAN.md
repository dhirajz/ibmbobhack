# 🤖 AI Agent Build Plan — Adaptive Viva Examiner

IBM Bob Dev Day Hackathon

---

# 🧭 1. Objective

Build an **AI-powered adaptive viva examiner** using IBM Bob and AI services that:

* Conducts viva via voice/text
* Asks adaptive follow-up questions
* Evaluates answers in real time
* Generates score + feedback

---

# 🧠 2. Agent-Based System Design

We will implement a **multi-agent system**:

### 🧩 Agents Overview

1. Question Generator Agent
2. Evaluator Agent
3. Follow-up Agent
4. Session Controller Agent

---

# ⚙️ 3. Step-by-Step Implementation Plan

---

## ✅ STEP 1: Setup Project

### Tasks:

* Setup frontend + backend folders
* Setup environment variables

### Suggested Stack:

* Frontend: React / HTML
* Backend:  Python (FastAPI)
* Database: Cloudant

---

## ✅ STEP 2: Define Data Models

### Viva Session

```
{
  session_id,
  student_id,
  topic,
  questions: [],
  answers: [],
  scores: [],
  final_score
}
```

### Question

```
{
  question_text,
  difficulty,
  concept_tag
}
```

---

## ✅ STEP 3: Build Question Generator Agent

### 🎯 Goal:

Generate initial viva questions

### 📌 Input:

* Topic (e.g., DBMS)
* Difficulty level

### 📤 Output:

* Structured question

### 🧠 Prompt (use in IBM Bob / watsonx.ai):

"Generate a viva voce question for undergraduate students on the topic: {{topic}}.
Difficulty: {{difficulty}}.
Ensure the question tests conceptual understanding.
Return only the question."

---

## ✅ STEP 4: Build Evaluator Agent

### 🎯 Goal:

Evaluate student answers

### 📌 Input:

* Question
* Student answer

### 📤 Output:

* Score (0–10)
* Feedback

### 🧠 Prompt:

"Evaluate the following student answer.

Question: {{question}}
Answer: {{answer}}

Criteria:

* Concept correctness
* Completeness
* Clarity

Return:
Score (0-10)
Feedback (2-3 lines)
Missing points"

---

## ✅ STEP 5: Build Follow-up Agent (CORE FEATURE)

### 🎯 Goal:

Generate adaptive follow-up questions

### Logic:

* Score > 7 → harder question
* Score < 5 → simpler clarification
* Else → same level

### 🧠 Prompt:

"Based on the student's answer and evaluation:

Question: {{question}}
Answer: {{answer}}
Score: {{score}}

Generate a follow-up viva question.

* If score is high → increase difficulty
* If low → simplify and probe basics

Return only the question."

---

## ✅ STEP 6: Build Session Controller Agent

### 🎯 Goal:

Control flow of viva session

### Responsibilities:

* Start session
* Ask question
* Capture answer
* Call evaluator
* Call follow-up agent
* Repeat (max 5 questions)
* Compute final score

---

## 🔄 4. Workflow Execution

1. Start session
2. Call Question Agent
3. Ask question (UI or voice)
4. Capture answer
5. Convert voice → text (if needed)
6. Call Evaluator Agent
7. Store score + feedback
8. Call Follow-up Agent
9. Repeat loop
10. End session → compute final result

---

## 🎤 5. Voice Integration (Optional but powerful)

### Use:

* Speech-to-Text → input
* Text-to-Speech → output

### Flow:

* AI speaks question
* Student answers verbally
* Convert to text → evaluate

---

## 🗄️ 6. Database Integration

Store:

* Sessions
* Questions
* Answers
* Scores

Use Cloudant collections:

* sessions
* users
* results

---

## 🖥️ 7. Frontend Screens

### 1. Faculty Panel

* Create viva
* Select topic

### 2. Student Panel

* Start viva
* Answer questions

### 3. Results Page

* Score
* Feedback
* Transcript

---

## 💰 8. Credit Optimization Strategy

* Limit questions to 3–5
* Cache questions
* Avoid repeated evaluation calls
* Use text mode fallback
* Use short prompts

---

## 🎥 9. Demo Plan (IMPORTANT)

### Scene 1:

Faculty creates viva

### Scene 2:

Student starts viva

### Scene 3:

AI asks question (voice/text)

### Scene 4:

Student answers

### Scene 5:

AI evaluates + follow-up

### Scene 6:

Final result screen

---

## 🧪 10. Testing Plan

Test cases:

* Correct answer
* Partial answer
* Wrong answer
* Empty input

---

## 📦 11. Repository Structure

```
/frontend
/backend
/database
README.md
```

---



## ⚠️ 13. Constraints

* Max 5 questions per session
* No personal data
* Use only allowed services
* Stay within credits

---

## 🏁 14. Final Output

* Viva transcript
* Score
* Feedback
* Analytics (optional)

---


# ✅ DONE CRITERIA

* Working viva session
* Adaptive questioning works
* Evaluation displayed
* Demo ready under 3 minutes

---
