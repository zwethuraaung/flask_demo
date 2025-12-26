from app import db
from datetime import datetime

class Note(db.Model):
    __tablename__ = 'notes'
    
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(50), nullable=False)  # e.g., "allergy", "dislike", "preference"
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    friend_id = db.Column(db.Integer, db.ForeignKey('friend.id'), nullable=False)
    
    # Relationship back to Friend
    friend = db.relationship('Friend', back_populates='notes')
    
    def __repr__(self):
        return f"<Note {self.category}: {self.content[:20]}>"
