# Event Ticket Booking System

## Project Description
The Event Ticket Booking System is a Python-based backend application that allows users to manage events and book tickets.

## Technologies Used
- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest

## Features
1. Create events
2. View all events
3. View a single event
4. Update event details
5. Delete events
6. Book event tickets
7. View all bookings
8. View a single booking
9. Cancel bookings
10. Input validation

## Project Structure

backend/
- app/
  - main.py
  - database.py
  - models.py
- tests/
  - test_main.py
- event_booking.db

## How to Run the Project

1. Activate the virtual environment:

   .\venv\Scripts\Activate.ps1

2. Open the backend folder in the terminal.

3. Run the application:

   python -m uvicorn app.main:app --reload

4. Open Swagger UI:

   http://127.0.0.1:8000/docs

## How to Run Tests

Run:

pytest -v

## Test Results

10 automated tests passed.