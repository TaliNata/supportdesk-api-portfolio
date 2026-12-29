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
- Ticket status management
- Ticket assignment to support agents
- Automatic tracking of ticket update timestamps
- Search and filtering by priority and status
- SQLite database integration
- Authentication using API tokens
- Role-based access control
- API testing with Postman
- Automated API checks using Python
- Ticket statistics and report generation
- Error handling and request timeouts

## API Filtering

The `GET /tickets` endpoint supports filtering and searching using query parameters.

Available parameters:

- `priority` — filter tickets by priority.
- `status` — filter tickets by status.
- `search` — search by keywords in ticket titles and descriptions.

Examples:

```text
/tickets?priority=high
/tickets?status=open
/tickets?priority=high&status=closed
/tickets?status=closed&search=Unable
```

Multiple filters can be combined in a single request.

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

## Postman Collection

The project includes a Postman collection with automated API tests.

[Download Postman Collection](supportdesk-api-portfolio.json)

The collection contains four requests:

- **POST** — Create Ticket
- **GET** — Get Ticket
- **PUT** — Update Ticket
- **DELETE** — Delete Ticket

### How to run

1. Import `supportdesk-api-portfolio.json` into Postman.
2. Configure the following environment variables:
   - `base_url` — `http://127.0.0.1:8000`
   - `api_token` — your API token
3. Select the environment and run the requests in order.

The collection includes automated tests for HTTP status codes and API responses. The ticket ID is saved automatically after creating a ticket.

## SQL Investigation

Extended the SupportDesk project with a relational SQLite database for practical SQL investigations.

### Database tables

- `tickets` — support tickets.
- `customers` — customer information.
- `ticket_comments` — ticket communication history.
- `ticket_history` — ticket change history.

### SQL skills demonstrated

- Data retrieval and filtering using `SELECT` and `WHERE`.
- Joining related tables using `JOIN` and `LEFT JOIN`.
- Identifying customers without tickets and tickets without comments.
- Aggregating data using `COUNT`, `GROUP BY`, and `ORDER BY`.
- Analyzing ticket activity and identifying the latest updates using `MAX`.

### SQL scripts are available in the `sql/` directory

- `schema.sql` — database structure.
- `queries.sql` — practical investigation queries.
