# 🏗️ System Architecture
## Adaptive Viva Examiner - Detailed Architecture

This document provides detailed architecture diagrams and explanations for the Adaptive Viva Examiner system.

---

## 🎯 High-Level Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        FP[Faculty Panel]
        SP[Student Panel]
        RP[Results Page]
    end
    
    subgraph "API Layer"
        API[FastAPI REST API]
    end
    
    subgraph "Agent Layer"
        SC[Session Controller]
        QG[Question Generator]
        EV[Evaluator Agent]
        FU[Follow-up Agent]
    end
    
    subgraph "Service Layer"
        WX[watsonx.ai Service]
        DB[Database Service]
    end
    
    subgraph "External Services"
        IBM[IBM watsonx.ai]
        CL[IBM Cloudant]
    end
    
    FP --> API
    SP --> API
    RP --> API
    
    API --> SC
    SC --> QG
    SC --> EV
    SC --> FU
    
    QG --> WX
    EV --> WX
    FU --> WX
    SC --> DB
    
    WX --> IBM
    DB --> CL
```

---

## 🔄 Session Workflow

```mermaid
sequenceDiagram
    participant F as Faculty
    participant UI as Frontend
    participant API as FastAPI
    participant SC as Session Controller
    participant QG as Question Generator
    participant EV as Evaluator
    participant FU as Follow-up Agent
    participant WX as watsonx.ai
    participant DB as Cloudant
    
    F->>UI: Create Session
    UI->>API: POST /sessions
    API->>SC: start_session()
    SC->>QG: generate_question()
    QG->>WX: Generate Q1
    WX-->>QG: Question text
    QG-->>SC: Question object
    SC->>DB: Save session
    DB-->>SC: Confirmed
    SC-->>API: Session + Q1
    API-->>UI: Session data
    UI-->>F: Show Q1
    
    Note over F,DB: Student answers Q1
    
    F->>UI: Submit Answer
    UI->>API: POST /answers
    API->>SC: process_answer()
    SC->>EV: evaluate_answer()
    EV->>WX: Evaluate
    WX-->>EV: Score + Feedback
    EV-->>SC: Evaluation
    SC->>FU: generate_followup()
    FU->>WX: Generate Q2
    WX-->>FU: Next question
    FU-->>SC: Question object
    SC->>DB: Update session
    DB-->>SC: Confirmed
    SC-->>API: Evaluation + Q2
    API-->>UI: Results
    UI-->>F: Show feedback + Q2
    
    Note over F,DB: Repeat for 5 questions
    
    SC->>SC: calculate_final_score()
    SC->>DB: Save final results
    SC-->>API: Complete results
    API-->>UI: Final results
    UI-->>F: Show results page
```

---

## 🤖 Multi-Agent System

```mermaid
graph LR
    subgraph "Session Controller Agent"
        SC[Orchestrator]
    end
    
    subgraph "Question Generator Agent"
        QG1[Prompt Builder]
        QG2[Response Parser]
        QG3[Question Validator]
    end
    
    subgraph "Evaluator Agent"
        EV1[Evaluation Prompt]
        EV2[Score Parser]
        EV3[Feedback Generator]
    end
    
    subgraph "Follow-up Agent"
        FU1[Difficulty Adjuster]
        FU2[Context Builder]
        FU3[Question Generator]
    end
    
    SC --> QG1
    SC --> EV1
    SC --> FU1
    
    QG1 --> QG2 --> QG3
    EV1 --> EV2 --> EV3
    FU1 --> FU2 --> FU3
    
    QG3 --> SC
    EV3 --> SC
    FU3 --> SC
```

---

## 📊 Data Flow

```mermaid
flowchart TD
    Start([Start Session]) --> Input[User Input: Topic, Difficulty]
    Input --> QGen[Question Generator]
    QGen --> Q1[Question 1]
    Q1 --> Answer1[Student Answer]
    Answer1 --> Eval1[Evaluator]
    Eval1 --> Score1{Score >= 8?}
    
    Score1 -->|Yes| Hard[Increase Difficulty]
    Score1 -->|No| Check2{Score <= 4?}
    Check2 -->|Yes| Easy[Decrease Difficulty]
    Check2 -->|No| Same[Maintain Difficulty]
    
    Hard --> FU1[Follow-up Agent]
    Easy --> FU1
    Same --> FU1
    
    FU1 --> Q2[Question 2]
    Q2 --> Answer2[Student Answer]
    Answer2 --> Eval2[Evaluator]
    Eval2 --> More{More Questions?}
    
    More -->|Yes| FU1
    More -->|No| Final[Calculate Final Score]
    Final --> Results[Generate Results]
    Results --> End([End Session])
```

---

## 🗄️ Database Schema

```mermaid
erDiagram
    VIVA_SESSION ||--o{ QUESTION : contains
    VIVA_SESSION ||--o{ ANSWER : contains
    VIVA_SESSION ||--o{ EVALUATION : contains
    
    VIVA_SESSION {
        string session_id PK
        string student_id
        string student_name
        string topic
        string difficulty_level
        string status
        float final_score
        datetime created_at
        datetime updated_at
        datetime completed_at
    }
    
    QUESTION {
        string question_id PK
        string session_id FK
        string question_text
        string difficulty
        string concept_tag
        datetime asked_at
    }
    
    ANSWER {
        string answer_id PK
        string question_id FK
        string answer_text
        datetime submitted_at
    }
    
    EVALUATION {
        string evaluation_id PK
        string question_id FK
        float score
        string feedback
        array missing_points
        datetime evaluated_at
    }
```

---

## 🔐 Security Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        Browser[Web Browser]
    end
    
    subgraph "Security Layer"
        CORS[CORS Middleware]
        ENV[Environment Variables]
        VAL[Input Validation]
    end
    
    subgraph "Application Layer"
        API[FastAPI Application]
    end
    
    subgraph "External Services"
        IAM[IBM IAM Authentication]
        WX[watsonx.ai]
        DB[Cloudant]
    end
    
    Browser --> CORS
    CORS --> VAL
    VAL --> API
    
    API --> ENV
    ENV --> IAM
    IAM --> WX
    IAM --> DB
```

---

## 🚀 Deployment Architecture

```mermaid
graph TB
    subgraph "Development"
        DevFE[React Dev Server<br/>localhost:3000]
        DevBE[FastAPI Dev Server<br/>localhost:8000]
    end
    
    subgraph "Production Option 1: IBM Cloud"
        CF[Cloud Foundry]
        K8S[Kubernetes]
    end
    
    subgraph "Production Option 2: Docker"
        DFE[Frontend Container]
        DBE[Backend Container]
    end
    
    subgraph "IBM Services"
        WX[watsonx.ai]
        CL[Cloudant]
    end
    
    DevFE -.->|Deploy| CF
    DevBE -.->|Deploy| CF
    
    DevFE -.->|Deploy| K8S
    DevBE -.->|Deploy| K8S
    
    DevFE -.->|Containerize| DFE
    DevBE -.->|Containerize| DBE
    
    CF --> WX
    CF --> CL
    K8S --> WX
    K8S --> CL
    DFE --> WX
    DBE --> CL
```

---

## 📡 API Architecture

```mermaid
graph LR
    subgraph "Client"
        FE[Frontend App]
    end
    
    subgraph "API Gateway"
        CORS[CORS Handler]
        AUTH[Auth Middleware]
        RATE[Rate Limiter]
    end
    
    subgraph "Endpoints"
        E1[POST /sessions]
        E2[POST /sessions/:id/answers]
        E3[GET /sessions/:id]
        E4[GET /sessions/:id/results]
        E5[GET /topics]
    end
    
    subgraph "Controllers"
        SC[Session Controller]
    end
    
    FE --> CORS
    CORS --> AUTH
    AUTH --> RATE
    
    RATE --> E1
    RATE --> E2
    RATE --> E3
    RATE --> E4
    RATE --> E5
    
    E1 --> SC
    E2 --> SC
    E3 --> SC
    E4 --> SC
```

---

## 🧠 AI Agent Decision Flow

```mermaid
flowchart TD
    Start([Receive Answer]) --> Parse[Parse Answer]
    Parse --> Eval[Evaluate Answer]
    Eval --> Score{Calculate Score}
    
    Score --> S1{Score >= 9}
    S1 -->|Yes| Excellent[Excellent Performance]
    S1 -->|No| S2{Score >= 7}
    
    S2 -->|Yes| Good[Good Performance]
    S2 -->|No| S3{Score >= 5}
    
    S3 -->|Yes| Average[Average Performance]
    S3 -->|No| S4{Score >= 3}
    
    S4 -->|Yes| Poor[Poor Performance]
    S4 -->|No| VeryPoor[Very Poor Performance]
    
    Excellent --> D1[Difficulty: +2 levels]
    Good --> D2[Difficulty: +1 level]
    Average --> D3[Difficulty: Same]
    Poor --> D4[Difficulty: -1 level]
    VeryPoor --> D5[Difficulty: -2 levels]
    
    D1 --> Generate[Generate Next Question]
    D2 --> Generate
    D3 --> Generate
    D4 --> Generate
    D5 --> Generate
    
    Generate --> Check{Questions < 5?}
    Check -->|Yes| Continue[Continue Session]
    Check -->|No| Finish[Finish Session]
    
    Continue --> Start
    Finish --> Results[Generate Results]
```

---

## 💾 State Management

```mermaid
stateDiagram-v2
    [*] --> Created: Create Session
    Created --> InProgress: Generate Q1
    InProgress --> InProgress: Answer & Evaluate
    InProgress --> Completed: 5 Questions Done
    InProgress --> Cancelled: User Cancels
    Completed --> [*]: View Results
    Cancelled --> [*]: Session Ended
    
    note right of InProgress
        Loop for each question:
        1. Show question
        2. Get answer
        3. Evaluate
        4. Generate follow-up
    end note
```

---

## 🔄 Component Interaction

```mermaid
graph TB
    subgraph "Frontend Components"
        FP[FacultyPanel.jsx]
        SP[StudentPanel.jsx]
        RP[ResultsPage.jsx]
        QC[QuestionCard.jsx]
        AI[AnswerInput.jsx]
    end
    
    subgraph "Services"
        API[api.js]
        CTX[SessionContext.jsx]
    end
    
    subgraph "Backend"
        BE[FastAPI Backend]
    end
    
    FP --> API
    SP --> QC
    SP --> AI
    SP --> API
    RP --> API
    
    QC --> CTX
    AI --> CTX
    
    API --> BE
    CTX --> API
```

---

## 📈 Scalability Architecture

```mermaid
graph TB
    subgraph "Load Balancer"
        LB[Load Balancer]
    end
    
    subgraph "Application Tier"
        APP1[FastAPI Instance 1]
        APP2[FastAPI Instance 2]
        APP3[FastAPI Instance N]
    end
    
    subgraph "Cache Layer"
        CACHE[Redis Cache<br/>Question Cache]
    end
    
    subgraph "Database Tier"
        DB1[Cloudant Primary]
        DB2[Cloudant Replica]
    end
    
    subgraph "AI Service"
        WX[watsonx.ai<br/>Auto-scaling]
    end
    
    LB --> APP1
    LB --> APP2
    LB --> APP3
    
    APP1 --> CACHE
    APP2 --> CACHE
    APP3 --> CACHE
    
    APP1 --> DB1
    APP2 --> DB1
    APP3 --> DB1
    
    DB1 --> DB2
    
    APP1 --> WX
    APP2 --> WX
    APP3 --> WX
```

---

## 🎯 Performance Optimization

```mermaid
flowchart LR
    subgraph "Request Optimization"
        R1[Batch Requests]
        R2[Async Operations]
        R3[Connection Pooling]
    end
    
    subgraph "Caching Strategy"
        C1[Question Cache]
        C2[Session Cache]
        C3[Response Cache]
    end
    
    subgraph "AI Optimization"
        A1[Short Prompts]
        A2[Structured Output]
        A3[Token Limits]
    end
    
    subgraph "Database Optimization"
        D1[Indexed Queries]
        D2[Batch Writes]
        D3[Read Replicas]
    end
    
    R1 --> C1
    R2 --> C2
    R3 --> C3
    
    C1 --> A1
    C2 --> A2
    C3 --> A3
    
    A1 --> D1
    A2 --> D2
    A3 --> D3
```

---

## 🔍 Monitoring Architecture

```mermaid
graph TB
    subgraph "Application"
        APP[FastAPI App]
    end
    
    subgraph "Logging"
        LOG[Application Logs]
        ERR[Error Logs]
        ACC[Access Logs]
    end
    
    subgraph "Metrics"
        M1[API Response Time]
        M2[AI Call Duration]
        M3[Database Latency]
        M4[Error Rate]
    end
    
    subgraph "Monitoring Tools"
        IBM[IBM Cloud Monitoring]
        DASH[Custom Dashboard]
    end
    
    APP --> LOG
    APP --> ERR
    APP --> ACC
    
    APP --> M1
    APP --> M2
    APP --> M3
    APP --> M4
    
    LOG --> IBM
    ERR --> IBM
    M1 --> DASH
    M2 --> DASH
    M3 --> DASH
    M4 --> DASH
```

---

## 🎨 Frontend Architecture

```mermaid
graph TB
    subgraph "App.jsx"
        Router[React Router]
    end
    
    subgraph "Pages"
        Home[Home Page]
        Faculty[Faculty Panel]
        Student[Student Panel]
        Results[Results Page]
    end
    
    subgraph "Components"
        QCard[QuestionCard]
        AInput[AnswerInput]
        Eval[EvaluationCard]
        Score[ScoreDisplay]
    end
    
    subgraph "Context"
        Session[SessionContext]
    end
    
    subgraph "Services"
        API[API Client]
    end
    
    Router --> Home
    Router --> Faculty
    Router --> Student
    Router --> Results
    
    Student --> QCard
    Student --> AInput
    Student --> Eval
    Results --> Score
    
    QCard --> Session
    AInput --> Session
    Session --> API
```

---

## 📱 Responsive Design

```mermaid
graph LR
    subgraph "Desktop View"
        D1[Full Layout]
        D2[Side-by-side]
        D3[Rich UI]
    end
    
    subgraph "Tablet View"
        T1[Stacked Layout]
        T2[Simplified Nav]
        T3[Touch Optimized]
    end
    
    subgraph "Mobile View"
        M1[Single Column]
        M2[Bottom Nav]
        M3[Minimal UI]
    end
    
    D1 -.->|Breakpoint| T1
    T1 -.->|Breakpoint| M1
    
    D2 -.->|Breakpoint| T2
    T2 -.->|Breakpoint| M2
    
    D3 -.->|Breakpoint| T3
    T3 -.->|Breakpoint| M3
```

---

## 🔧 Development Workflow

```mermaid
flowchart TD
    Start([Start Development]) --> Setup[Setup Environment]
    Setup --> Backend[Build Backend]
    Backend --> Agents[Implement Agents]
    Agents --> API[Create API]
    API --> Frontend[Build Frontend]
    Frontend --> Integration[Integration Testing]
    Integration --> Demo[Demo Preparation]
    Demo --> Deploy[Deployment]
    Deploy --> End([Production Ready])
    
    Backend -.->|Iterate| Backend
    Agents -.->|Iterate| Agents
    Frontend -.->|Iterate| Frontend
    Integration -.->|Fix Issues| Backend
    Integration -.->|Fix Issues| Frontend
```

---

## 🎯 Architecture Principles

### 1. Separation of Concerns
- Frontend handles UI/UX
- Backend handles business logic
- Agents handle AI operations
- Services handle external integrations

### 2. Modularity
- Each agent is independent
- Components are reusable
- Services are pluggable

### 3. Scalability
- Stateless API design
- Horizontal scaling ready
- Caching strategies

### 4. Maintainability
- Clear code structure
- Type safety with Pydantic
- Comprehensive documentation

### 5. Security
- Environment-based configuration
- IAM authentication
- Input validation
- CORS protection

---

**Architecture designed for IBM Bob Dev Day Hackathon** 🚀