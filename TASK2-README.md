
# SWYNEX AI Workflow Automation Internship

## Task 2: Connect Mock APIs and Webhooks

### Project
Simulated Lead Routing Integration

### Objective
To connect a local mock API and webhook to process fictional lead events using the routing logic developed in Task 1.

### Technologies Used
- Python
- Flask
- Pandas
- Requests
- Google Colab
- GitHub

### Input Data
The supplied practice-data.csv containing 24 fictional lead records.

Fields:
- event_id
- lead_id
- segment
- status
- attempt

### Workflow
1. Lead event data is sent in JSON format.
2. The webhook receives the incoming event on port 5001.
3. The webhook forwards the event to the mock API on port 5000.
4. The mock API validates the input.
5. The existing Task 1 routing function processes the event.
6. The assigned owner is returned and saved in a CSV file.

### Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Missing required field | PASS |
| T04 | Invalid status | PASS |

All four integration tests produced the expected results.

### Dataset Processing
- Input records: 24
- Output records: 24
- Output file: api-webhook-output.csv

### Assumptions
The positive-integer validation for attempt is inherited from Task 1. The supplied data dictionary does not specify a valid range.

### Limitations
- This is a local mock integration.
- No real CRM or production API is connected.
- All records are fictional practice data.
- Production authentication and security are not implemented.
