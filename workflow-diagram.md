flowchart TD
    A([Start]) --> B[Read practice-data.csv]
    B --> C{Required columns present?}
    C -- No --> X[Stop with input error]
    C -- Yes --> D[Check each lead record]
    D --> E{Required values valid?}
    E -- No --> R[Review Required]
    E -- Yes --> F{Duplicate event_id?}
    F -- Yes --> R
    F -- No --> G{Valid attempt, segment and status?}
    G -- No --> R
    G -- Yes --> H{Status}
    H -- Open --> I[Assign team based on segment]
    H -- Pending --> J[Pending Queue]
    H -- Closed --> K[Closed - No Active Assignment]
    I --> L[Write routed-leads.csv]
    J --> L
    K --> L
    R --> L
    L --> M[Save validation evidence]
    M --> N([End])
