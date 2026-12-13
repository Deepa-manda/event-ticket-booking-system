from sqlalchemy import Column, Integer, String
from app.database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    location = Column(String)
    price = Column(Integer)
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    event_id = Column(Integer, nullable=False)
    number_of_tickets = Column(Integer, nullable=False)
    total_price = Column(Integer, nullable=False)