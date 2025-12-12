from app import db


class Location(db.Model):
    """Store location information. (city, country)"""

    id = db.Column(db.Integer, primary_key=True)

    city = db.Column(db.String(100), nullable=False)

    country = db.Column(db.String(100), nullable=False)

    friends = db.relationship("Friend", back_populates="location")

    def __repr__(self):
        return f"<Location id={self.id} city={self.city} country={self.country}>"
