# Smart Expense Tracker API

A RESTful API built using **FastAPI** to manage personal expenses. The application allows users to add, view, filter, calculate totals, and delete expenses. Data is stored locally in a JSON file, so no database setup is required.

---

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Interactive API documentation with Swagger UI

---

## Project Structure

```
smart-expense-tracker/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   └── expenses.json
│
└── tests/
    ├── __init__.py
    └── test_api.py
```

---

## Requirements

- Python 3.10 or later
- pip

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/smart-expense-tracker.git
cd smart-expense-tracker
```

### 2. Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Server

Start the FastAPI development server:

```bash
uvicorn src.main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/total` | Calculate total expenses |
| GET | `/expenses/total/{category}` | Calculate total by category |
| DELETE | `/expenses/{id}` | Delete an expense |

---

## Example Request

### Add Expense

**POST** `/expenses`

```json
{
  "title": "Lunch",
  "amount": 250,
  "category": "Food",
  "date": "2026-07-31"
}
```

### Example Response

```json
{
  "id": 1,
  "title": "Lunch",
  "amount": 250,
  "category": "Food",
  "date": "2026-07-31"
}
```

---

## Data Storage

Expense data is stored locally in:

```
src/expenses.json
```

No external database is required.

---

## Running Tests

Run the test suite with:

```bash
pytest
```

---

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON File Storage
- Pytest

---

## Future Improvements

- Update existing expenses
- Search expenses by title
- Monthly expense summary
- Docker support
- SQLite database integration

