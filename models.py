# Import SQLAlchemy tools
from sqlalchemy import MetaData
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy_serializer import SerializerMixin  # Makes it easy to convert models to dictionaries/JSON


# Naming convention for database constraints
# This ensures consistent names for indexes, primary keys, foreign keys, unique constraints, etc.
naming_convention = {
    "ix": "ix_%(column_0_label)s",  # index
    "uq": "uq_%(table_name)s_%(column_0_name)s",  # unique constraint
    "ck": "ck_%(table_name)s_%(constraint_name)s",  # check constraint
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",  # foreign key
    "pk": "pk_%(table_name)s",  # primary key
}

# Apply naming convention to SQLAlchemy metadata
metadata = MetaData(naming_convention=naming_convention)

# Create SQLAlchemy database instance
db = SQLAlchemy(metadata=metadata)


# HERO MODEL
class Hero(db.Model, SerializerMixin):
    __tablename__ = "heroes"  # Table name in database

    # Exclude the "hero" field inside hero_powers to prevent infinite recursion when serializing
    serialize_rules = ("-hero_powers.hero",)

    # Columns
    id = db.Column(db.Integer, primary_key=True)  # Primary key
    name = db.Column(db.String, nullable=False)  # Real name of hero
    super_name = db.Column(db.String, nullable=False)  # Superhero name

    # Relationship to HeroPower
    hero_powers = db.relationship(
        "HeroPower",
        back_populates="hero",  # Connects back to HeroPower.hero
        cascade="all, delete-orphan"  # Delete related hero_powers if hero is deleted
    )



# POWER MODEL
class Power(db.Model, SerializerMixin):
    __tablename__ = "powers"  # Table name

    # Exclude the "power" field inside hero_powers to avoid infinite recursion
    serialize_rules = ("-hero_powers.power",)

    # Columns
    id = db.Column(db.Integer, primary_key=True)  # Primary key
    name = db.Column(db.String, nullable=False)  # Name of the power
    description = db.Column(db.String, nullable=False)  # Description of the power

    # Relationship to HeroPower
    hero_powers = db.relationship(
        "HeroPower",
        back_populates="power",  # Connects back to HeroPower.power
        cascade="all, delete-orphan"  # Delete related hero_powers if power is deleted
    )


    # Validation for description
    @validates("description")
    def validate_description(self, key, description):
        """
        Ensure description is at least 20 characters.
        Raises ValueError if validation fails.
        """
        if not description or len(description) < 20:
            raise ValueError("Description must be at least 20 characters long")
        return description



# HEROPOWER MODEL -link table for many-to-many
class HeroPower(db.Model, SerializerMixin):
    __tablename__ = "hero_powers"  # Table name

    # Exclude recursive relationships to prevent infinite loops
    serialize_rules = ("-hero.hero_powers", "-power.hero_powers")

    # Columns
    id = db.Column(db.Integer, primary_key=True)  # Primary key
    strength = db.Column(db.String, nullable=False)  # Strength level

    hero_id = db.Column(db.Integer, db.ForeignKey("heroes.id"))  # Foreign key to hero
    power_id = db.Column(db.Integer, db.ForeignKey("powers.id"))  # Foreign key to power

    # Relationships
    hero = db.relationship("Hero", back_populates="hero_powers")  # Connect to Hero
    power = db.relationship("Power", back_populates="hero_powers")  # Connect to Power


    # Validation for strength
    @validates("strength")
    def validate_strength(self, key, strength):
        """
        Ensure strength is either 'Strong', 'Average', or 'Weak'.
        Raises ValueError if invalid.
        """
        if strength not in ["Strong", "Average", "Weak"]:
            raise ValueError("Strength must be Strong, Average, or Weak")
        return strength
