from app import db
from datetime import datetime


class Friend(db.Model):
    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    birthday = db.Column(db.Date, nullable=True)

    favorite_food = db.Column(db.String(100), nullable=True)

    mbti = db.Column(db.String(4), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.now)

    contact_number = db.Column(db.String(15), nullable=True)

    # forign key to location table  
    location_id = db.Column(db.Integer, db.ForeignKey('location.id'), nullable=True)


    #relationship
    location = db.relationship('Location', back_populates='friends', cascade='all, delete-orphan')
    hobbies = db.relationship('Hobby', secondary='friend_hobbies', back_populates='friends', cascade='all, delete-orphan')
    skills = db.relationship('Skill', secondary='friend_skills', back_populates='friends', cascade='all, delete-orphan')
    nicknames = db.relationship('Nickname', back_populates='friends', cascade='all, delete-orphan')  
    notes = db.relationship('Note', back_populates='friend', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Friend {self.name}>"
