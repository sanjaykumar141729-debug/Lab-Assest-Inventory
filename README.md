
# Lab Asset Inventory and Validation

## Internship
Swynex Security Analyst Internship

## Task
Task 01 - Inventory Lab Assets

## Objective
To create a structured asset register from supplied
fictional practice data and validate the records.

## Technologies
- Kali Linux
- Python 3
- Pandas
- CSV
- Git and GitHub

## Project Results
- Total event records: 24
- Unique assets: 3
- LAB-01: 8 events
- LAB-02: 9 events
- LAB-03: 7 events

## Validation
T01 - Normal input: PASS
T02 - Empty input: PASS
T03 - Duplicate event ID: PASS

## Generated Files
- output/asset-register.csv
- validation/validation-results.csv
- validation/completed-validation-template.csv

## Assumptions
The supplied data does not include asset-owner
information. Therefore, owner details are not invented.

## Limitations
This is a simulated practice lab audit.
No real systems were scanned or accessed.

## Execution

Install dependencies:

pip install -r requirements.txt

Run:

python src/build_inventory.py
