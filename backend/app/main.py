from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field
from app.database import engine, Base
from app import models
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db


app = FastAPI(
    title="Event Ticket Booking System",
    description="API for managing events and ticket bookings",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
Base.metadata.create_all(bind=engine)
events = [
    {
        "id": 1,
        "name": "Music Concert",
        "location": "Hyderabad",
        "price": 500
    },
    {
        "id": 2,
        "name": "Tech Conference",
        "location": "Hyderabad",
        "price": 1000
    }
]
class Event(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=2)
    location: str = Field(min_length=2)
    price: int = Field(ge=0)
class BookingCreate(BaseModel):
    customer_name: str = Field(min_length=2)
    event_id: int
    number_of_tickets: int = Field(gt=0)

@app.get("/")
def root():
    return {
        "message": "Event Ticket Booking API is running"
    }
@app.get("/events")
def get_events(db: Session = Depends(get_db)):
    return db.query(models.Event).all()
  
@app.get("/events/{event_id}")
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(models.Event).filter(
        models.Event.id == event_id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event

@app.post("/events")
def create_event(event: Event, db: Session = Depends(get_db)):

    new_event = models.Event(
        id=event.id,
        name=event.name,
        location=event.location,
        price=event.price
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return {
        "message": "Event created successfully",
        "event": new_event
    }
@app.put("/events/{event_id}")
def update_event(
    event_id: int,
    updated_event: Event,
    db: Session = Depends(get_db)
):
    event = db.query(models.Event).filter(
        models.Event.id == event_id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    event.name = updated_event.name
    event.location = updated_event.location
    event.price = updated_event.price

    db.commit()
    db.refresh(event)

    return {
        "message": "Event updated successfully",
        "event": event
    }
@app.delete("/events/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):

    event = db.query(models.Event).filter(
        models.Event.id == event_id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    db.delete(event)
    db.commit()

    return {
        "message": "Event deleted successfully"
    }
@app.post("/bookings")
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):

    event = db.query(models.Event).filter(
        models.Event.id == booking.event_id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if booking.number_of_tickets <= 0:
        raise HTTPException(
            status_code=400,
            detail="Number of tickets must be greater than zero"
        )

    total_price = event.price * booking.number_of_tickets

    new_booking = models.Booking(
        customer_name=booking.customer_name,
        event_id=booking.event_id,
        number_of_tickets=booking.number_of_tickets,
        total_price=total_price
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return {
        "message": "Tickets booked successfully",
        "booking": new_booking
    }
@app.get("/bookings")
def get_bookings(db: Session = Depends(get_db)):
    return db.query(models.Booking).all()
@app.get("/bookings/{booking_id}")
def get_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = db.query(models.Booking).filter(
        models.Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking
@app.delete("/bookings/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = db.query(models.Booking).filter(
        models.Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    db.delete(booking)
    db.commit()

    return {
        "message": "Booking cancelled successfully"
    }
def test_create_event():
    response = client.post(
        "/events",
        json={
            "id": 10,
            "name": "Cricket Match",
            "location": "Hyderabad",
            "price": 300
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Event created successfully"