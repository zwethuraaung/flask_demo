from app import db

friend_skills = db.Table(
    "friend_skills",
    db.Column("friend_id", db.Integer, db.ForeignKey("friend.id"), primary_key=True),
    db.Column("skill_id", db.Integer, db.ForeignKey("skill.id"), primary_key=True),
)

class Skill(db.Model):
    """Store skill information."""

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    friends = db.relationship(
        "Friend", back_populates="skills", secondary="friend_skills"
    )

    def __repr__(self):
        return f"<Skill id={self.id} name={self.name}>"
