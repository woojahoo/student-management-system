
# Student Management System

A Python-based student management system.

## Features

- Add, query, update and delete students.
- Calculate average scores.
- Sort students by score.
- JSON-based data persistence.
- Logging and exception handling.
- Automated testing with pytest.

## Project Structure

- `main.py`: Application entry point.
- `student_service.py`: Student business logic.
- `storage.py`: JSON file storage.
- `exceptions.py`: Custom exceptions.
- `utils.py`: Utility functions.
- `tests/`: Automated tests.

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Run Tests

```bash
pytest -q
```