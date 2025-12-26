from app import db

class Nickname(db.Model):
    __tablename__ = 'nicknames'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    friend_id = db.Column(db.Integer, db.ForeignKey('friend.id'), nullable=False)
    
    # Relationship back to Friend
    friend = db.relationship('Friend', back_populates='nicknames')
    
    def __repr__(self):
        return f"<Nickname {self.name}>"
