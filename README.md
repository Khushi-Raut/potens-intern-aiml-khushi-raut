# Triage Agent with Real Tool Calling

An AI-powered agentic ticket triage system that analyzes free-text IT support requests, selects appropriate tools, assigns categories and priorities, and provides explainable decision traces.

The goal of this project is to build an autonomous support triage workflow where the agent can retrieve relevant information, make decisions, execute actions using tools, and escalate uncertain cases to human support.

---

# Features

- Agent-based workflow
- Real Python tool calling
- Knowledge base semantic search
- Similar historical ticket search
- Automated ticket categorization
- Priority assignment using P0/P1/P2 scheme
- Human-in-the-loop escalation for low-confidence cases
- Explainable reasoning trace for every decision
- Streamlit-based user interface
- Baseline comparison with direct classification approach
- Evaluation examples with generated outputs

---

# System Architecture

The system follows an agentic architecture where the agent acts as the decision-making layer between user input and available tools.

```text
                    User Ticket
                        |
                        v

              Agent Orchestrator

                        |
        --------------------------------
        |                              |
        v                              v

 Knowledge Base Search        Historical Ticket Search

        |                              |
        --------------------------------

                        |
                        v

              Evidence Selection

                        |
                        v

             Priority Assignment

                        |
                        v

              Action Selection

        -------------------------------
        |                             |
        v                             v

 Draft Acknowledgement        Human Escalation

                        |
                        v

              Streamlit Interface
```

---

# Project Structure

```
potens-intern-aiml-khushi-raut/

│
├── agent.py                 # Agent decision-making workflow
├── tools.py                 # Callable tools used by the agent
├── baseline.py              # Baseline classifier implementation
├── evaluate.py              # Evaluation script
├── app.py                   # Streamlit user interface
├── config.py                # Configuration values
├── utils.py                 # Utility functions
│
├── data/
│   ├── kb.json              # Knowledge base articles
│   └── tickets.json         # Historical support tickets
│
├── examples/
│   ├── input_01.json
│   ├── input_02.json
│   ├── ...
│   └── outputs/
│       ├── output_01.json
│       └── ...
│
├── logs/
│   └── .gitkeep
│
├── requirements.txt
└── README.md
```

---

# Installation and Setup

## 1. Clone Repository

```bash
git clone https://github.com/Khushi-Raut/potens-intern-aiml-khushi-raut.git

cd potens-intern-aiml-khushi-raut
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment:

### Linux

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

The user can:

- Select predefined support tickets
- Enter custom IT support queries

The system provides:

- Ticket category
- Priority level
- Confidence score
- Selected next action
- Reasoning trace
- Generated acknowledgement or escalation decision

---

# Running Evaluation

The project contains predefined test cases and generated outputs inside the `examples` folder.

Run:

```bash
python3 evaluate.py
```

The evaluation compares:

1. Agent-based triage workflow
2. Baseline single-prompt classification approach

Generated outputs are stored in:

```
examples/outputs/
```

---

# Supported Categories

The system currently supports the following categories:

| Category | Examples |
|----------|----------|
| Account | Password reset, MFA authentication issues |
| Network | VPN, Wi-Fi and connectivity problems |
| Hardware | Laptop issues, printer problems, overheating |
| Software | Application failures and installation requests |
| Access Request | Permission and shared resource access |

---

# Priority Scheme

The agent assigns one of three priority levels:

| Priority | Description |
|----------|-------------|
| P0 | Critical issue requiring immediate attention |
| P1 | High-impact issue affecting user productivity |
| P2 | Normal support request |

---

# Agent Workflow

For every incoming ticket, the agent performs the following steps:

## 1. Knowledge Base Search

The agent searches available knowledge base articles to find relevant troubleshooting information.

## 2. Similar Ticket Search

The agent searches previously resolved tickets to identify similar incidents and possible solutions.

## 3. Evidence Selection

The agent compares retrieved information and selects the most relevant evidence based on confidence score.

## 4. Priority Assignment

The issue severity and confidence score are used to assign the ticket priority.

## 5. Next Action Selection

The agent selects the appropriate action:

- Generate acknowledgement response
- Escalate to human support

---

# Available Tools

The agent uses real Python functions as callable tools.

## 1. search_kb()

Searches the knowledge base for relevant troubleshooting information.

Input:

- User ticket description

Output:

- Matching knowledge base article
- Confidence score
- Search trace


## 2. search_similar_tickets()

Searches previous resolved tickets for similar problems.

Input:

- User ticket description

Output:

- Similar ticket
- Resolution information
- Confidence score


## 3. draft_acknowledgement()

Generates an acknowledgement message based on category and priority.

Input:

- Ticket category
- Priority

Output:

- Response message


## 4. escalate_to_human()

Escalates uncertain cases for manual review.

Triggered when:

- Confidence score is below the defined threshold

---

# Design Decisions

## Local Semantic Search

A TF-IDF based retrieval approach was implemented instead of depending on external LLM APIs.

Reasons:

- No API key dependency
- Zero operational cost
- Fully local execution
- Easy reproduction during evaluation


## Tool-Based Architecture

The system separates decision-making from execution.

The agent selects tools for:

- Information retrieval
- Response generation
- Human escalation

This improves modularity and makes the workflow easier to debug.


## Explainability

Every decision provides:

- Confidence score
- Reasoning trace
- Selected tool
- Explanation field

This avoids silent decisions and improves transparency.


## Human-in-the-loop Design

Low-confidence cases are escalated instead of forcing incorrect predictions.

This improves reliability for ambiguous support requests.

---

# Baseline Comparison

A simple baseline classifier was implemented to compare against the agent-based workflow.

The baseline performs direct classification without:

- Tool selection
- Retrieval process
- Reasoning trace
- Human escalation

The comparison highlights the benefits of an agent architecture in terms of explainability and decision control.

---

# Development Approach

The project was developed incrementally with separate commits for:

- Initial project setup
- Data and configuration setup
- Tool implementation
- Agent orchestration
- Baseline implementation
- Evaluation pipeline
- Streamlit interface
- Documentation

Each feature was committed separately to maintain a clear development history.

---

# Limitations

Current limitations:

- TF-IDF retrieval may not capture deeper semantic relationships compared to embedding-based methods.
- Knowledge base and historical tickets are stored locally as JSON files.
- Dataset size is limited and created for demonstration purposes.
- No authentication layer is implemented for the Streamlit application.
- Runtime logs are stored locally and are not connected to a database.

---

# Future Improvements

Possible improvements:

- Replace TF-IDF with embedding-based semantic search.
- Integrate vector databases such as FAISS or ChromaDB.
- Add production LLM integration with structured tool calling.
- Add authentication and user management.
- Store tickets and feedback in a production database.
- Add learning from human corrections.
- Add monitoring dashboards for accuracy and performance.

---

# AI USE LOG

AI assistants were used during development for architecture discussion, code review, debugging support, and documentation improvement.

| AI Tool | Approximate Usage | Purpose |
|---------|-------------------|---------|
| ChatGPT | Approximately 50+ messages | Project architecture planning, implementation guidance, debugging, Streamlit UI improvements, Git workflow guidance, and README preparation |
| Claude | Approximately 5-10 messages | Code review suggestions, identifying improvements in tools.py and agent.py, and production-oriented feedback |


All AI-generated suggestions were reviewed, modified, and integrated manually according to project requirements.