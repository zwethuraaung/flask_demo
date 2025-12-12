from app import create_app, db
from app.models import Friend, Location, Hobby, Skill
from datetime import date

app = create_app()

with app.app_context():
    # Create location
    bangkok = Location(city="Bangkok", country="Thailand")
    db.session.add(bangkok)
    db.session.commit()
    
    # Create hobbies
    gaming = Hobby(name="Gaming")
    coding = Hobby(name="Coding")
    db.session.add_all([gaming, coding])
    db.session.commit()
    
    # Create skills
    python = Skill(name="Python")
    db.session.add(python)
    db.session.commit()
    
    # Create friend
    john = Friend(
        name="John Doe",
        birthday=date(1995, 5, 15),
        mbti="INFP",
        location_id=bangkok.id
    )
    john.hobbies.append(gaming)
    john.hobbies.append(coding)
    john.skills.append(python)
    
    db.session.add(john)
    db.session.commit()
    
    print(f"Created: {john}")
    print(f"Location: {john.location}")
    print(f"Hobbies: {john.hobbies}")
    print(f"Skills: {john.skills}")