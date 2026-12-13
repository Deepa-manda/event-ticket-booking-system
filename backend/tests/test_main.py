from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Event Ticket Booking API is running"
    }


def test_create_event():
    response = client.post(
        "/events",
        json={
            "id": 100,
            "name": "Cricket Match",
            "location": "Hyderabad",
            "price": 300
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Event created successfully"


def test_get_events():
    response = client.get("/events")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_event():
    response = client.get("/events/100")

    assert response.status_code == 200
    assert response.json()["name"] == "Cricket Match"


def test_update_event():
    response = client.put(
        "/events/100",
        json={
            "id": 100,
            "name": "Updated Cricket Match",
            "location": "Hyderabad",
            "price": 400
        }
    )

    assert response.status_code == 200
    assert response.json()["event"]["name"] == "Updated Cricket Match"
def test_create_booking():
    response = client.post(
        "/bookings",
        json={
            "customer_name": "Ravi",
            "event_id": 100,
            "number_of_tickets": 2
        }
    )

    assert response.status_code == 200
    assert response.json()["booking"]["total_price"] == 800


def test_get_bookings():
    response = client.get("/bookings")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_booking():
    response = client.get("/bookings/1")

    assert response.status_code == 200
    assert response.json()["customer_name"] == "Ravi"


def test_delete_booking():
    response = client.delete("/bookings/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Booking cancelled successfully"
def test_delete_event():
    response = client.delete("/events/100")

    assert response.status_code == 200
    assert response.json()["message"] == "Event deleted successfully"
