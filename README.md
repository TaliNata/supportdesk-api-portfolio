# SupportDesk API

## Project Overview

SupportDesk API is a ticket management system built with Python and FastAPI.

The project simulates a technical support environment where users can create, view, update, and delete support tickets.

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Postman
- Requests
- Python-dotenv

## Features

- REST API with CRUD operations
- Ticket creation and management
- Search and filtering by priority
- SQLite database integration
- Authentication using API tokens
- Role-based access control
- API testing with Postman
- Automated API checks using Python
- Ticket statistics and report generation
- Error handling and request timeouts

## Python Automation

The `api_check.py` script:

- Checks API availability
- Retrieves support tickets
- Searches tickets by keywords
- Filters tickets by priority
- Calculates ticket statistics
- Identifies urgent tickets
- Generates a timestamped text report

## Project Structure

- `main.py` — FastAPI application
- `database.py` — database operations
- `api_check.py` — Python automation script
- `supportdesk.db` — local SQLite database (generated locally)
- `api_report.txt` — generated report
- `.env` — environment variables
- `.gitignore` — excluded files
- `requirements.txt` — Python dependencies
- `README.md` — project documentation

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
fastapi dev main.py
```

Run the automation script:

```bash
python api_check.py
```

## Purpose

This project was created as a practical portfolio project to demonstrate skills in API support, Python automation, REST API testing, SQL, and troubleshooting.
