# Import Flask and request for reading incoming data
from app import app
from flask import Flask, request
from models import db, Hero, Power, HeroPower

# HERO ROUTES
@app.get("/heroes")
def get_heroes():
    """
    Return all heroes.
    Only include: id, name, super_name
    """
    heroes = Hero.query.all()  # Get all heroes from the database
    # Convert each hero to a dictionary and return as a list
    return [hero.to_dict(only=("id", "name", "super_name")) for hero in heroes], 200


@app.get("/heroes/<int:id>")
def get_hero(id):
    """
    Return one hero by ID including hero_powers.
    If hero not found, return error message.
    """
    hero = Hero.query.get(id)  # Look up hero by id
    if not hero:
        return {"error": "Hero not found"}, 404
    return hero.to_dict(), 200



# POWER ROUTES
@app.get("/powers")
def get_powers():
    """
    Return all powers.
    """
    powers = Power.query.all()
    return [power.to_dict() for power in powers], 200


@app.get("/powers/<int:id>")
def get_power(id):
    """
    Return one power by ID.
    If power not found, return error message.
    """
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404
    return power.to_dict(), 200


@app.patch("/powers/<int:id>")
def update_power(id):
    """
    Update a power's description.
    Send JSON body with: {"description": "new description"}
    """
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404

    data = request.get_json()  # Get data from request body
    try:
        power.description = data["description"]  # Update description
        db.session.commit()  # Save to database
        return power.to_dict(), 200
    except Exception:
        return {"errors": ["validation errors"]}, 400



# HERO_POWER ROUTE
@app.post("/hero_powers")
def create_hero_power():
    """
    Create a new HeroPower.
    Send JSON body with:
    {
        "strength": "Average",
        "hero_id": 1,
        "power_id": 2
    }
    """
    data = request.get_json()  # Read JSON body
    try:
        hero_power = HeroPower(
            strength=data["strength"],
            hero_id=data["hero_id"],
            power_id=data["power_id"]
        )
        db.session.add(hero_power)  # Add to session
        db.session.commit()  # Save to database
        return hero_power.to_dict(), 201
    except Exception:
        return {"errors": ["validation errors"]}, 400
