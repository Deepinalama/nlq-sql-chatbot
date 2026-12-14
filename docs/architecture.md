# Architecture

```mermaid
flowchart TD
    U[User] --> A[app.py<br/>Streamlit UI]
    A --> L[llm/client.py]
    P[llm/prompts.py] --> L
    S[database/schema.py] --> P
    L -->|prompt| G[(Groq API)]
    G -->|SQL| L
    A --> V[security/sql_guard.py<br/>SELECT-only check]
    V --> D[database/connection.py]
    D -->|query| DB[(PostgreSQL)]
    DB -->|rows| A
    C[config/settings.py] -.-> L
    C -.-> D
```

## Layers
- **UI:** `app.py` only collects input and displays results.
- **LLM:** turns a question into SQL.
- **Security:** blocks anything that isn't a single read-only SELECT.
- **Database:** connection handling and `run_query`.
- **Config:** the only module that reads secrets and environment variables.