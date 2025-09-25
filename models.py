from sqlmodel import SQLModel, Field
from typing import Optional
import json


# -----------------------
# Train Trip
# -----------------------
class TrainTrip(SQLModel, table=True):
    trip_id: Optional[int] = Field(default=None, primary_key=True)
    train_name: str
    start: str
    end: str
    stations: str  # เก็บเป็น comma-separated list


# -----------------------
# Coach
# -----------------------
class Coach:
    type: str
    count: int
    seats_per_coach: int


# -----------------------
# Train Detail
# -----------------------
class TrainDetail(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    train_name: str
    trip_id: int
    start: str
    end: str
    coaches: str  # เก็บเป็น JSON string


# -----------------------
# Ticket
# -----------------------
class Ticket(SQLModel, table=True):
    ticket_id: Optional[int] = Field(default=None, primary_key=True)
    trip_id: int
    train_name: str
    coach_type: str
    quantity: int


# -----------------------
# Seat
# -----------------------
class Seat(SQLModel, table=True):
    seat_id: Optional[int] = Field(default=None, primary_key=True)
    trip_id: int
    train_name: str
    start: str
    end: str
    station: str
    coach_type: str
    seat_number: str
    passenger_name: str
