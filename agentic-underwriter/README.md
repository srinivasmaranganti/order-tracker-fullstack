# Agentic Underwriting Assistant

A fully self-contained Python project that demonstrates how to build an **agentic AI workflow** for consumer lending.  
This project simulates an underwriting assistant that:

- Loads loan applications  
- Computes credit score and DTI using tools  
- Retrieves relevant policy sections using a lightweight vector store  
- Applies policy rules  
- Produces a **structured underwriting decision**  
- Generates a **human-readable explanation**  

No external LLMs or cloud services are required — everything runs locally.

---

## 🚀 Features

### ✔ Agentic Workflow
A planner agent orchestrates:
1. Credit score calculation  
2. DTI calculation  
3. Policy retrieval  
4. Policy evaluation  
5. Decision generation  
6. Explanation generation  

### ✔ Tools
- `credit_score_tool.py` — mock credit score model  
- `dti_calculator.py` — debt-to-income calculation  
- `policy_checker.py` — simple rule-based policy engine  
- `data_loader.py` — loads applications from JSON  

### ✔ Retrieval System
A minimal vector store using:
- Bag-of-words embeddings  
- Cosine similarity  
- Markdown policy documents  

### ✔ Structured Outputs
Decisions include:
- `decision` (approve / refer / decline)  
- `risk_grade`  
- `reasons`  
- `policy_refs`  

---

## 📁 Project Structure

agentic-underwriter/
│
├── README.md
├── requirements.txt
│
├── main.py
│
├── src/
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── underwriting_agent.py
│   │   └── explanation_agent.py
│   │
│   ├── tools/
│   │   ├── credit_score_tool.py
│   │   ├── dti_calculator.py
│   │   ├── policy_checker.py
│   │   └── data_loader.py
│   │
│   ├── retrieval/
│   │   ├── embedder.py
│   │   ├── vector_store.py
│   │   └── policy_retriever.py
│   │
│   └── models/
│       ├── application_schema.py
│       └── decision_schema.py
│
└── data/
├── applications.json
└── policies/
├── credit_policy.md
└── income_policy.md

##Example input:
From the project root:

```bash
python main.py --app-id A123


##Example output:
Decision: APPROVE
Risk Grade: B
Reasons:
 - DTI within acceptable range
 - Credit score meets minimum threshold
Policy References:
 - Credit Policy Section 2.1
 - Income Policy Section 3.1

Explanation:
Applicant: Jane Doe (ID: A123)
Requested amount: 25000.00, Annual income: 85000.00, Monthly debt: 1200.00
Derived metrics: credit score 640, DTI 0.17

Decision: APPROVE (Risk grade: B)
...
