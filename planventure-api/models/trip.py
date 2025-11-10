from app import db, BaseModel
from datetime import datetime, timezone

class Trip(BaseModel):
    __tablename__ = 'trips'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    destination = db.Column(db.String(200), nullable=False, index=True)

    # Use timezone-aware datetimes
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)

    # Optional coordinates (latitude / longitude)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)

    # Itinerary stored as JSON (list of steps, or string on DBs without JSON support)
    itinerary = db.Column(db.JSON)

    # Relationship to User
    user = db.relationship('User', backref=db.backref('trips', lazy='dynamic'))

    def __init__(self, user_id, destination, start_date=None, end_date=None, latitude=None, longitude=None, itinerary=None):
        self.user_id = user_id
        self.destination = destination
        self.start_date = start_date
        self.end_date = end_date
        self.latitude = latitude
        self.longitude = longitude
        self.itinerary = itinerary

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'destination': self.destination,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'itinerary': self.itinerary,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self):
        return f'<Trip {self.destination} ({self.id})>'
