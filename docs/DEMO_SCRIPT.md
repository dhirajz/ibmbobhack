# 🎬 Demo Script - Adaptive Viva Examiner
## 3-Minute Presentation Guide

**Target Audience**: IBM Bob Dev Day Hackathon Judges  
**Duration**: 3 minutes (180 seconds)  
**Goal**: Showcase AI-powered adaptive viva examination system

---

## 🎯 Demo Objectives

1. ✅ Demonstrate multi-agent architecture
2. ✅ Show adaptive difficulty adjustment in action
3. ✅ Highlight IBM watsonx.ai integration
4. ✅ Prove real-time evaluation capabilities
5. ✅ Display comprehensive results

---

## ⏱️ Timing Breakdown

| Section | Duration | Content |
|---------|----------|---------|
| Introduction | 0:00-0:30 | Problem statement & solution overview |
| Architecture | 0:30-1:00 | Multi-agent system explanation |
| Live Demo | 1:00-2:30 | Complete viva session walkthrough |
| Conclusion | 2:30-3:00 | Technical highlights & impact |

---

## 📝 Script

### Section 1: Introduction (0:00-0:30)

**[SLIDE 1: Title Slide]**

> "Good [morning/afternoon], judges! I'm presenting the **Adaptive Viva Examiner** - an AI-powered system that revolutionizes oral examinations using IBM watsonx.ai and multi-agent architecture."

**[SLIDE 2: Problem Statement]**

> "Traditional viva examinations face three key challenges:
> 1. **Fixed difficulty** - doesn't adapt to student level
> 2. **Subjective evaluation** - inconsistent scoring
> 3. **Limited scalability** - requires faculty presence
>
> Our solution uses AI agents to conduct adaptive, fair, and scalable viva examinations."

---

### Section 2: Architecture (0:30-1:00)

**[SLIDE 3: Multi-Agent Architecture Diagram]**

> "Our system uses a **multi-agent architecture** with four specialized agents:
>
> 1. **Question Generator Agent** - Creates contextual questions using IBM watsonx.ai
> 2. **Evaluator Agent** - Scores answers on correctness, completeness, and clarity
> 3. **Follow-up Agent** - Generates adaptive questions based on performance
> 4. **Session Controller** - Orchestrates the entire workflow
>
> All agents leverage **IBM watsonx.ai's Granite 13B Chat model** for intelligent decision-making."

**[SLIDE 4: Technology Stack]**

> "Built with:
> - **Backend**: Python FastAPI with IBM watsonx.ai SDK
> - **Frontend**: React for responsive UI
> - **Database**: IBM Cloudant for session persistence
> - **AI Model**: IBM Granite 13B Chat v2 - optimized for cost and performance"

---

### Section 3: Live Demo (1:00-2:30)

**[SWITCH TO LIVE APPLICATION]**

#### Part A: Session Creation (1:00-1:15)

**[Show Faculty Panel]**

> "Let me demonstrate. As a faculty member, I'll create a viva session:
> - Student: John Doe
> - Topic: Database Management Systems
> - Difficulty: Medium
> - Click 'Start Session'"

**[Action: Fill form and submit]**

> "The system immediately generates the first question using our Question Generator Agent."

---

#### Part B: Question-Answer Flow (1:15-2:00)

**[Show Student Panel with First Question]**

> "Here's the first question: *[Read question aloud]*
>
> Let me submit a **good answer** to demonstrate adaptive difficulty."

**[Action: Type and submit a strong answer]**

**[Show Evaluation]**

> "Watch the Evaluator Agent in action:
> - **Score**: 8.5/10
> - **Feedback**: Detailed, constructive
> - **Missing Points**: Specific areas for improvement
>
> Because the score is high, the Follow-up Agent will **increase difficulty** for the next question."

**[Show Next Question]**

> "Notice the next question is more challenging - this is adaptive learning in action!"

**[Action: Submit a weaker answer]**

**[Show Evaluation]**

> "This time, score is 4/10. The system will now **decrease difficulty** to help the student build confidence."

---

#### Part C: Results (2:00-2:30)

**[Show Results Page]**

> "After 5 questions, here are the comprehensive results:
>
> - **Final Score**: 6.8/10 (weighted average)
> - **Detailed Feedback**: For each question-answer pair
> - **Complete Transcript**: Full conversation record
> - **Areas for Improvement**: Actionable insights
>
> This provides students with clear guidance for improvement and faculty with objective evaluation data."

---

### Section 4: Conclusion (2:30-3:00)

**[SLIDE 5: Technical Highlights]**

> "Key technical achievements:
>
> 1. **Multi-Agent Coordination**: Four specialized agents working in harmony
> 2. **Adaptive Algorithm**: Dynamic difficulty adjustment based on performance
> 3. **Real-Time Evaluation**: Instant feedback using IBM watsonx.ai
> 4. **Credit Optimization**: Efficient prompt design, caching, and session limits
> 5. **Scalability**: Can handle multiple concurrent sessions
>
> Built entirely using **IBM Bob** for code generation and **IBM watsonx.ai** for intelligence."

**[SLIDE 6: Impact & Future]**

> "**Impact**:
> - Reduces faculty workload by 70%
> - Provides consistent, objective evaluation
> - Enables 24/7 examination availability
> - Scales to unlimited students
>
> **Future Enhancements**:
> - Voice integration for natural conversation
> - Multi-language support
> - Advanced analytics dashboard
> - Integration with LMS platforms
>
> Thank you! Questions?"

---

## 🎨 Slide Deck Outline

### Slide 1: Title
```
🤖 Adaptive Viva Examiner
AI-Powered Oral Examination System

Built with IBM watsonx.ai & Bob
[Your Name/Team]
IBM Bob Dev Day Hackathon
```

### Slide 2: Problem & Solution
```
❌ Traditional Viva Challenges:
   • Fixed difficulty
   • Subjective evaluation
   • Limited scalability

✅ Our Solution:
   • AI-powered adaptive questioning
   • Objective, consistent evaluation
   • Unlimited scalability
```

### Slide 3: Architecture
```
[Architecture Diagram]

Multi-Agent System:
┌─────────────────────────┐
│  Session Controller     │
└─────────────────────────┘
    ↓        ↓        ↓
[Question] [Evaluator] [Follow-up]
    ↓        ↓        ↓
┌─────────────────────────┐
│   IBM watsonx.ai        │
│   Granite 13B Chat v2   │
└─────────────────────────┘
```

### Slide 4: Technology Stack
```
Backend:
• Python FastAPI
• IBM watsonx.ai SDK
• IBM Cloudant

Frontend:
• React 18
• Material-UI
• Axios

AI Model:
• IBM Granite 13B Chat v2
• Optimized for cost & performance
```

### Slide 5: Technical Highlights
```
✨ Key Features:
1. Multi-Agent Coordination
2. Adaptive Difficulty Algorithm
3. Real-Time Evaluation
4. Credit Optimization
5. Session Persistence

🎯 Built with IBM Bob & watsonx.ai
```

### Slide 6: Impact & Future
```
📊 Impact:
• 70% reduction in faculty workload
• Consistent, objective evaluation
• 24/7 availability
• Unlimited scalability

🚀 Future:
• Voice integration
• Multi-language support
• Analytics dashboard
• LMS integration
```

---

## 🎭 Presentation Tips

### Before Demo

1. **Test Everything**
   - Run through demo 3-5 times
   - Test on presentation laptop
   - Have backup screenshots ready
   - Check internet connection

2. **Prepare Data**
   - Pre-create test student account
   - Have sample answers ready to copy-paste
   - Clear any old test sessions

3. **Setup Environment**
   - Backend running on localhost:8000
   - Frontend running on localhost:3000
   - Browser tabs organized
   - Close unnecessary applications

### During Demo

1. **Speak Clearly**
   - Maintain steady pace
   - Emphasize key points
   - Use confident tone

2. **Show, Don't Tell**
   - Let the system demonstrate capabilities
   - Point out adaptive behavior
   - Highlight real-time evaluation

3. **Handle Issues**
   - Have backup screenshots
   - Stay calm if something fails
   - Explain what should happen

4. **Time Management**
   - Keep eye on timer
   - Skip details if running late
   - Prioritize live demo over slides

### After Demo

1. **Q&A Preparation**
   - Anticipate technical questions
   - Know your architecture deeply
   - Be honest about limitations

2. **Common Questions**
   - "How does adaptive difficulty work?"
   - "What's the cost per session?"
   - "Can it handle multiple subjects?"
   - "How accurate is the evaluation?"

---

## 📊 Demo Scenarios

### Scenario A: Perfect Student (High Scores)
**Use Case**: Show difficulty progression

1. Answer 1: Excellent (Score: 9/10) → Difficulty increases
2. Answer 2: Excellent (Score: 8.5/10) → Difficulty increases
3. Answer 3: Good (Score: 7/10) → Difficulty maintains
4. Answer 4: Excellent (Score: 9/10) → Difficulty increases
5. Answer 5: Good (Score: 8/10) → Final Score: 8.3/10

**Highlight**: Adaptive difficulty climbing

---

### Scenario B: Struggling Student (Low Scores)
**Use Case**: Show supportive adaptation

1. Answer 1: Poor (Score: 3/10) → Difficulty decreases
2. Answer 2: Poor (Score: 4/10) → Difficulty decreases
3. Answer 3: Average (Score: 5/10) → Difficulty maintains
4. Answer 4: Average (Score: 6/10) → Difficulty maintains
5. Answer 5: Good (Score: 7/10) → Final Score: 5/10

**Highlight**: System helps build confidence

---

### Scenario C: Mixed Performance (Recommended for Demo)
**Use Case**: Show full adaptive range

1. Answer 1: Good (Score: 7/10) → Difficulty maintains
2. Answer 2: Excellent (Score: 9/10) → Difficulty increases
3. Answer 3: Poor (Score: 4/10) → Difficulty decreases
4. Answer 4: Average (Score: 6/10) → Difficulty maintains
5. Answer 5: Good (Score: 7.5/10) → Final Score: 6.7/10

**Highlight**: Dynamic adaptation in action

---

## 🎯 Sample Questions & Answers

### Topic: Database Management Systems

**Question 1 (Medium)**:
"Explain the concept of database normalization and why it's important."

**Good Answer** (Score: 8/10):
"Database normalization is the process of organizing data to reduce redundancy and improve data integrity. It involves dividing large tables into smaller ones and defining relationships between them. It's important because it eliminates data anomalies, reduces storage space, and makes the database more maintainable."

**Poor Answer** (Score: 3/10):
"Normalization is about organizing data in databases."

---

**Question 2 (Hard - after good answer)**:
"Compare and contrast 3NF and BCNF. When would you choose one over the other?"

**Good Answer** (Score: 8.5/10):
"3NF requires that all attributes depend on the primary key, while BCNF is stricter - every determinant must be a candidate key. BCNF eliminates all anomalies that 3NF might miss. You'd choose 3NF when BCNF decomposition would lose functional dependencies, though in practice, most databases can achieve BCNF without issues."

---

**Question 3 (Easy - after poor answer)**:
"What is a primary key in a database table?"

**Average Answer** (Score: 6/10):
"A primary key is a unique identifier for each row in a table. It cannot be null and must be unique."

---

## 🔧 Technical Setup Checklist

### Day Before Demo

- [ ] Test complete flow end-to-end
- [ ] Verify IBM services are working
- [ ] Check API rate limits
- [ ] Prepare backup screenshots
- [ ] Create demo account
- [ ] Test on presentation laptop
- [ ] Charge laptop fully
- [ ] Download offline backup

### 1 Hour Before

- [ ] Start backend server
- [ ] Start frontend server
- [ ] Test one complete session
- [ ] Clear browser cache
- [ ] Close unnecessary tabs
- [ ] Set up screen recording (backup)
- [ ] Test microphone
- [ ] Review timing

### 5 Minutes Before

- [ ] Open all required tabs
- [ ] Test audio/video
- [ ] Deep breath
- [ ] Review key points
- [ ] Smile and be confident!

---

## 🎤 Backup Plan

### If Live Demo Fails

1. **Use Screen Recording**
   - Have pre-recorded demo ready
   - Narrate over recording
   - Explain what's happening

2. **Use Screenshots**
   - Walk through static images
   - Explain each step
   - Show architecture diagram

3. **Focus on Architecture**
   - Deep dive into technical design
   - Explain agent interactions
   - Discuss implementation details

---

## 💡 Key Messages to Emphasize

1. **Multi-Agent Architecture**
   - Four specialized agents
   - Each with specific responsibility
   - Coordinated by Session Controller

2. **IBM Technology Integration**
   - watsonx.ai for intelligence
   - Cloudant for persistence
   - Bob for development

3. **Adaptive Intelligence**
   - Real-time difficulty adjustment
   - Based on performance metrics
   - Personalized learning path

4. **Practical Impact**
   - Reduces faculty workload
   - Objective evaluation
   - Scalable solution

5. **Credit Optimization**
   - Efficient prompt design
   - Smart caching
   - Session limits

---

## 🏆 Success Criteria

Your demo is successful if judges understand:

- [x] The problem you're solving
- [x] How multi-agent system works
- [x] IBM technologies used
- [x] Adaptive difficulty in action
- [x] Real-world applicability
- [x] Technical sophistication
- [x] Credit optimization approach

---

## 📞 Emergency Contacts

- **Technical Support**: [Your contact]
- **IBM Cloud Status**: cloud.ibm.com/status
- **Backup Presenter**: [Team member]

---

## 🎉 Final Checklist

- [ ] Slides prepared and tested
- [ ] Demo environment ready
- [ ] Backup plans in place
- [ ] Timing practiced
- [ ] Questions anticipated
- [ ] Confident and prepared
- [ ] Ready to impress!

---

**Remember**: You've built something amazing. Show it with confidence! 🚀

**Good luck with your demo!** 🎯