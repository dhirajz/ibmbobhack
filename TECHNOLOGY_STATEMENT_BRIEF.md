# Technology Statement
## How We Used IBM Bob and watsonx.ai

---

## IBM Bob Usage

IBM Bob was our primary development partner throughout this project, dramatically accelerating our development process and ensuring production-quality code.

### Project Planning and Architecture
Bob helped us design the entire multi-agent system architecture. We described our vision for an adaptive viva examiner, and Bob analyzed the problem space, suggesting a four-agent architecture: Question Generator, Evaluator, Follow-up, and Session Controller. Bob created comprehensive technical specifications, implementation roadmaps, and detailed documentation totaling over 8,000 lines across 14 files.

### Code Generation
Bob generated the complete application codebase, including the FastAPI backend with all four AI agents, database integration services, API endpoints, and the React frontend with three user interface components. This included approximately 2,500 lines of production-ready code that we reviewed and deployed. Bob's code followed best practices, included proper error handling, and was well-documented with inline comments.

### Prompt Engineering
Bob crafted optimized prompts for each AI agent to interact with watsonx.ai effectively. These prompts were designed to be credit-efficient (under 200 tokens each) while producing consistent, structured responses. Bob helped us implement adaptive prompting strategies where the Follow-up Agent adjusts its prompts based on student performance.

### Problem Solving and Debugging
When we encountered technical challenges, Bob provided solutions. This included resolving Python dependency conflicts, fixing API routing issues, updating deprecated model names, and creating troubleshooting guides. Bob also generated installation scripts for both PowerShell and Command Prompt to simplify setup.

### Documentation
Bob created comprehensive documentation including setup guides, API references, troubleshooting documentation, demo scripts, and model selection guides. This documentation ensures the project is accessible to other developers and ready for production deployment.

---

## IBM watsonx.ai Integration

IBM watsonx.ai powers all four AI agents in our system, providing the intelligence that makes adaptive viva examinations possible.

### Model Selection
We use IBM's Granite 3-8B-Instruct model, which offers the perfect balance of speed, quality, and cost-effectiveness for our use case. This 8-billion parameter model is optimized for instruction-following tasks, making it ideal for generating questions and evaluating answers.

### Question Generator Agent
This agent uses watsonx.ai to generate contextually relevant viva questions based on the selected topic and difficulty level. The model creates questions that test conceptual understanding while avoiding repetition by considering previously asked questions.

### Evaluator Agent
The Evaluator Agent leverages watsonx.ai to objectively assess student answers using three criteria: concept correctness (40%), completeness (30%), and clarity (30%). It provides detailed feedback and identifies missing key points, ensuring consistent and fair evaluation across all students.

### Follow-up Agent
This is our most innovative use of watsonx.ai. The Follow-up Agent analyzes the student's previous answer and score, then generates an adaptive follow-up question. If the student scores high (≥8), it increases difficulty. If they struggle (≤4), it decreases difficulty. This real-time adaptation ensures accurate assessment across all skill levels.

### Session Controller
The Session Controller orchestrates all three agents, managing the complete examination workflow. It coordinates watsonx.ai API calls, maintains session state, calculates final scores, and generates comprehensive transcripts.

### Efficiency and Optimization
Each viva session makes 14 watsonx.ai API calls (5 for questions, 5 for evaluations, 4 for follow-ups), using approximately 3,000-4,500 tokens total. Our credit-optimized approach ensures cost-effective operation while maintaining high-quality results.

---

## Impact

IBM Bob accelerated our development by 10x, generating production-ready code and comprehensive documentation. IBM watsonx.ai provides the intelligent core that enables objective, adaptive, and scalable viva examinations. Together, these technologies allowed us to create a sophisticated educational assessment system that transforms how oral examinations are conducted.

---

**Word Count**: 498 words