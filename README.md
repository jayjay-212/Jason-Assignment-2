# Assignment API

A small REST API built with FastAPI for managing assignments.

The API allows users to:

* Create assignments
* View all assignments
* View one assignment by ID
* Delete assignments

Assignments are stored in memory while the application is running. No database is required.

## Project Structure

```text
assignment2/
│
├── main.py
├── models.py
├── storage.py
├── README.md
│
└── routes/
    └── assignments.py
```

## Requirements

* Python 3.10+
* FastAPI
* Uvicorn

## Installation

Clone or download the project and open the project directory in your terminal.

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install fastapi uvicorn
```

## Running the API

Start the FastAPI development server with:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint            | Description          |
| ------ | ------------------- | -------------------- |
| POST   | `/assignments`      | Create an assignment |
| GET    | `/assignments`      | Get all assignments  |
| GET    | `/assignments/{id}` | Get one assignment   |
| DELETE | `/assignments/{id}` | Delete an assignment |

## Example Request

### Create an Assignment

Send a `POST` request to:

```text
/assignments
```

with:

```json
{
  "title": "Complete FastAPI exercise",
  "due_date": "2026-08-30",
  "done": false
}
```

Example response:

```json
{
  "id": 1,
  "title": "Complete FastAPI exercise",
  "due_date": "2026-08-30",
  "done": false
}
```

The API automatically generates the assignment ID.

## Validation

Assignment titles must contain between 3 and 100 characters.

Invalid data is rejected by FastAPI with a `422 Unprocessable Entity` response.

For example:

```json
{
  "title": "Hi",
  "due_date": "2026-08-30",
  "done": false
}
```

## Error Handling

If an assignment with the requested ID does not exist, the API returns:

```text
404 Not Found
```

with a response such as:

```json
{
  "detail": "Assignment not found"
}
```

## Storage

Assignments are stored in memory while the API is running.

This means all stored assignments will be lost when the application is stopped or restarted.
