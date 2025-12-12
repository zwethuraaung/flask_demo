from app import db

# joint table for many-to-many relationship between Friend and Hobby
friend_hobbies = db.Table(
    "friend_hobbies",
    db.Column("friend_id", db.Integer, db.ForeignKey("friend.id"), primary_key=True),
    db.Column("hobby_id", db.Integer, db.ForeignKey("hobby.id"), primary_key=True),
)


class Hobby(db.Model):
    """Store hobby information."""

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False, unique=True)

    description = db.Column(db.String(255), nullable=True)

    friends = db.relationship("Friend", back_populates="hobbies", secondary=friend_hobbies)

    def __repr__(self):
        return f"<Hobby id={self.id} name={self.name}>"
