
# Task 2: Original-to-Output Workflow

```mermaid
flowchart TD
    A[Practice Data or JSON Event] --> B[Webhook Receiver - Port 5001]
    B --> C[Mock API - Port 5000]
    C --> D[Input Validation]
    D --> E[Task 1 Routing Logic]
    E --> F[Assigned Owner or Review Required]
    F --> G[api-webhook-output.csv]
