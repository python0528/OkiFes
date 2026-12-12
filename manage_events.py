
from app import app
from models import db, Event


with app.app_context():
    events = Event.query.all()

    for event in events:
        print(event.id, event.title, event.place, event.date)
