from fastapi import FastAPI, Query, Depends
from typing import Optional
from sqlmodel import Session
from models import TrainTrip, TrainDetail, Ticket, Seat
from database import init_db, get_session
import json

app = FastAPI()
init_db()


@app.post("/traintrips/")
def create_trip(trip: TrainTrip, session: Session = Depends(get_session)):
    trip.stations = ",".join(trip.stations if isinstance(trip.stations, list) else [])  # แปลง list -> string
    session.add(trip)
    session.commit()
    session.refresh(trip)
    return trip


@app.get("/traintrips/")
def get_trips(train_name: Optional[str] = Query(None), session: Session = Depends(get_session)):
    trips = session.query(TrainTrip).all()
    for t in trips:
        t.stations = t.stations.split(",") if t.stations else []
    if train_name:
        return [t for t in trips if train_name.lower() in t.train_name.lower()]
    return trips


@app.post("/trains/")
def create_train_detail(detail: TrainDetail, session: Session = Depends(get_session)):
    detail.coaches = json.dumps(detail.coaches) if isinstance(detail.coaches, list) else detail.coaches
    session.add(detail)
    session.commit()
    session.refresh(detail)
    return detail


@app.get("/trains/")
def get_trains(train_name: Optional[str] = Query(None), session: Session = Depends(get_session)):
    details = session.query(TrainDetail).all()
    for d in details:
        try:
            d.coaches = json.loads(d.coaches)
        except Exception:
            d.coaches = []
    if train_name:
        return [d for d in details if train_name.lower() in d.train_name.lower()]
    return details



@app.post("/tickets/")
def create_ticket(ticket: Ticket, session: Session = Depends(get_session)):
    session.add(ticket)
    session.commit()
    session.refresh(ticket)
    return ticket


@app.get("/tickets/")
def get_tickets(session: Session = Depends(get_session)):
    return session.query(Ticket).all()


@app.post("/seats/")
def create_seat(seat: Seat, session: Session = Depends(get_session)):
    session.add(seat)
    session.commit()
    session.refresh(seat)
    return seat


@app.get("/seats/")
def get_seats(session: Session = Depends(get_session)):
    return session.query(Seat).all()
