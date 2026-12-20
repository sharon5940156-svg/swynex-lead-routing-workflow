# SWYNEX – Lead Routing Workflow

## 1. Project Overview

This project implements a Python-based lead routing workflow using synthetic practice data. It validates incoming lead records and assigns them to the appropriate team based on lead segment and status.

Invalid records and duplicate event IDs are flagged for manual review.

## 2. Technologies Used

- Python
- Pandas
- CSV
- Google Colab
- GitHub

## 3. Routing Rules

| Lead Segment | Status | Routing Result |
|---|---|---|
| Small business | Open | Small Business Team |
| Mid-market | Open | Mid-Market Team |
| Enterprise | Open | Enterprise Team |
| Any valid segment | Pending | Pending Queue |
| Any valid segment | Closed | Closed - No Active Assignment |
| Invalid or missing values | Any | Review Required |
| Duplicate event ID | Any | Review Required |

## 4. Validation Rules

The workflow checks:

- Required input columns are present.
- Required record values are not missing.
- Lead segment and status belong to the accepted values.
- Attempt is a positive integer.
- Duplicate event IDs are flagged for review.

**Assumption:** The attempt field is expected to contain a positive integer. Its business meaning was not specified in the supplied practice data.

## 5. Project Files

| File | Purpose |
|---|---|
| `practice-data.csv` | Original practice input data |
| `lead_routing.py` | Python routing implementation |
| `routed-leads.csv` | Processed routing output |
| `validation-results.csv` | Core validation test evidence |
| `duplicate-validation-results.csv` | Duplicate event validation evidence |
| `workflow-diagram.md` | Workflow process diagram |

## 6. How to Run

1. Install Python.
2. Install Pandas:

   `pip install pandas`

3. Keep `practice-data.csv` and `lead_routing.py` in the same folder.
4. Run:

   `python lead_routing.py`

5. The workflow generates `routed-leads.csv`.

## 7. Assumptions

- Team ownership is used instead of assigning individual employees.
- Open leads are assigned according to their segment.
- Pending leads remain in the Pending Queue.
- Closed leads receive no active team assignment.
- Invalid records and duplicate event IDs are flagged for review.
- Attempt values must be positive integers as a project validation assumption.
- The workflow uses synthetic practice data and simulated routing rules.

## 8. Limitations

- No live CRM integration.
- No automatic email or notification system.
- No individual employee assignment.
- Routing uses predefined rules, not machine learning.
- Duplicate event IDs are flagged for review; automated duplicate resolution is not implemented.
- The workflow is a demonstration and is not connected to a production system.

## 9. Project Status

Python routing implementation, workflow documentation, and validation evidence have been added to the repository.

## 10. Internship Details

**Program:** SWYNEX AI Workflow Automation Internship  
**Task:** Task 1 – Map Workflow  
**Author:** Thatiparthi Sharon

