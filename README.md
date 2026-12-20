# SWYNEX – Lead Routing Workflow

## Project Overview
This project implements a Python-based lead routing workflow. It validates incoming lead records and assigns them to the appropriate team based on lead segment and status.

## Technologies Used
- Python
- Pandas
- CSV files
- GitHub

## Routing Rules

| Lead Segment | Status | Routing Result |
|---|---|---|
| Small business | Open | Small Business Team |
| Mid-market | Open | Mid-Market Team |
| Enterprise | Open | Enterprise Team |
| Any valid segment | Pending | Pending Queue |
| Any valid segment | Closed | Closed - No Active Assignment |
| Invalid or missing values | Any | Review Required |

## Project Files
- `practice-data.csv` – Original practice input data.
- `routed-leads.csv` – Processed output with assigned owners.
- `lead_routing.py` – Python implementation of the routing workflow.
- `validation-results.csv` – Validation test results (to be added).

## How to Run

1. Install Python.
2. Install Pandas:

   `pip install pandas`

3. Keep `practice-data.csv` and `lead_routing.py` in the same folder.
4. Run:

   `python lead_routing.py`

5. The workflow generates `routed-leads.csv`.

## Assumptions
- Team ownership is used instead of assigning individual employees.
- Open leads are assigned according to their segment.
- Pending leads remain in the Pending Queue.
- Closed leads receive no active team assignment.
- Invalid or missing routing information is flagged for review.
- This is a simulated workflow using practice data, not a live CRM integration.

## Limitations
- No live CRM integration or automatic notifications.
- No individual employee assignment.
- Routing is rule-based, not machine learning.
- Duplicate event detection and attempt-value validation are not yet implemented.

## Project Status
Initial implementation completed. Validation improvements and evidence documentation are in progress.

---
**Project:** SWYNEX AI Workflow Automation Internship – Task 1  
**Author:** Thatiparthi Sharon
