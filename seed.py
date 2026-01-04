from models import db, Hero, Power, HeroPower
from app import app

def seed_database():
    """
    Reset the database and add initial data for heroes, powers, and hero_powers.
    """
    #  RESET DATABASE
    db.drop_all()  # Drop all existing tables
    db.create_all()  # Recreate tables based on models

    #HEROES
    # Define a list of 10 heroes
    hero_list = [
        {"name": "Kamala Khan", "super_name": "Ms. Marvel"},
        {"name": "Doreen Green", "super_name": "Squirrel Girl"},
        {"name": "Gwen Stacy", "super_name": "Spider-Gwen"},
        {"name": "Janet Van Dyne", "super_name": "The Wasp"},
        {"name": "Wanda Maximoff", "super_name": "Scarlet Witch"},
        {"name": "Carol Danvers", "super_name": "Captain Marvel"},
        {"name": "Jean Grey", "super_name": "Dark Phoenix"},
        {"name": "Ororo Munroe", "super_name": "Storm"},
        {"name": "Kitty Pryde", "super_name": "Shadowcat"},
        {"name": "Elektra Natchios", "super_name": "Elektra"}
    ]

    heroes = []
    # Add each hero to the database session
    for h in hero_list:
        hero = Hero(name=h["name"], super_name=h["super_name"])
        db.session.add(hero)
        heroes.append(hero)  # Keep track of hero objects for HeroPower relationships

    # POWERS 
    # Define powers with descriptions >= 20 characters
    power_list = [
        {"name": "super strength", "description": "Grants the wielder extraordinary super-human strength"},
        {"name": "flight", "description": "Allows the wielder to fly through the skies at supersonic speed"},
        {"name": "super human senses", "description": "Enhances all five senses to super-human levels"},
        {"name": "elasticity", "description": "Can stretch and contort the human body to extreme lengths"},
        {"name": "telepathy", "description": "Allows reading and controlling the thoughts of others"},
        {"name": "invisibility", "description": "Makes the wielder completely invisible to the naked eye"},
    ]

    powers = []
    # Add each power to the database session
    for p in power_list:
        power = Power(name=p["name"], description=p["description"])
        db.session.add(power)
        powers.append(power)  # Keep track of power objects for HeroPower relationships

    # Commit heroes and powers so they get assigned IDs
    db.session.commit()

    # HEROPOWERS
    # Define HeroPower relationships
    hero_power_list = [
        {"hero": heroes[0], "power": powers[1], "strength": "Strong"},   # Ms. Marvel - Flight
        {"hero": heroes[1], "power": powers[3], "strength": "Average"},  # Squirrel Girl - Elasticity
        {"hero": heroes[2], "power": powers[2], "strength": "Weak"},     # Spider-Gwen - Super Human Senses
        {"hero": heroes[3], "power": powers[0], "strength": "Strong"},   # The Wasp - Super Strength
        {"hero": heroes[4], "power": powers[4], "strength": "Strong"},   # Scarlet Witch - Telepathy
        {"hero": heroes[5], "power": powers[1], "strength": "Strong"},   # Captain Marvel - Flight
        {"hero": heroes[6], "power": powers[4], "strength": "Average"},  # Dark Phoenix - Telepathy
        {"hero": heroes[7], "power": powers[5], "strength": "Weak"},     # Storm - Invisibility
        {"hero": heroes[8], "power": powers[3], "strength": "Average"},  # Shadowcat - Elasticity
        {"hero": heroes[9], "power": powers[0], "strength": "Weak"},     # Elektra - Super Strength
    ]

    # Add each HeroPower to the database
    for hp in hero_power_list:
        hero_power = HeroPower(
            hero_id=hp["hero"].id,
            power_id=hp["power"].id,
            strength=hp["strength"]
        )
        db.session.add(hero_power)

    # Commit HeroPowers to the database
    db.session.commit()
    print("Database seeded successfully!")


#RUN SEED SCRIPT
if __name__ == "__main__":
    # Provide application context so database operations work
    with app.app_context():
        seed_database()
