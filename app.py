from flask import Flask, request, jsonify
from config import create_app, db
from models import Hero, Power, HeroPower

# Create app instance
app = create_app()


@app.route("/")
def home():
    return "Welcome to the Superheroes"

# GET /heroes - list all heroes
@app.route("/heroes", methods=["GET"])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([h.to_dict(only=("id", "name", "super_name")) for h in heroes])


# GET /heroes/<id> - get single hero with hero_powers
@app.route("/heroes/<int:id>", methods=["GET"])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return {"error": "Hero not found"}, 404
    return hero.to_dict()


# GET /powers - list all powers
@app.route("/powers", methods=["GET"])
def get_powers():
    powers = Power.query.all()
    return jsonify([p.to_dict() for p in powers])


# GET /powers/<id> - get single power
@app.route("/powers/<int:id>", methods=["GET"])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404
    return power.to_dict()


# PATCH /powers/<id> - update power description
@app.route("/powers/<int:id>", methods=["PATCH"])
def patch_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404

    data = request.get_json()
    try:
        power.description = data["description"]
        db.session.commit()
        return power.to_dict()
    except Exception as e:
        return {"errors": [str(e)]}, 400


# POST /hero_powers - create a new HeroPower
@app.route("/hero_powers", methods=["POST"])
def create_hero_power():
    data = request.get_json()
    try:
        hero_power = HeroPower(
            strength=data["strength"],
            hero_id=data["hero_id"],
            power_id=data["power_id"]
        )
        db.session.add(hero_power)
        db.session.commit()
        return hero_power.to_dict(), 201
    except Exception as e:
        return {"errors": [str(e)]}, 400


# RUN SERVER
if __name__ == "__main__":
    app.run(debug=True, port=5555)
