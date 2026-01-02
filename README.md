### SUPERHEROES ###

- This is a Flask REST API for tracking superheroes and their superpowers
- It allows users to view heroes, powers, assign powers to heroes, and update power descriptions 


### Technologies used ###

1. Python 
2. Flask - runs on port 5555
3. Flask SQLAlchemy 
4. Flask migrate 
5. SQLite - default database
6. Postman -for testing 
7. SQLAlchemy-Serializer (for JSON serialization)


### The project demonstarates:

- Flask REST APIs
- SQLAlchemy relationships 
- Database migrations
- Validation
- JSON responses 


### The API allows you to:

- List heroes and their superpowers
- List powers and update descriptions
- Assign powers to heroes
- Ensure validations for strength and power description
- Return JSON in the format specified by the assignment


### Features ###

- Heroes Management 
 Retrieve all heroes or a single hero with nested powers

- Powers Management 
 Retrieve all powers, a single power, and update power descriptions

- Hero-Powers 
Assign a power to a hero with a strength rating (`Strong`, `Average`, `Weak`)

- Validations :
  - `HeroPower.strength` must be one of `Strong`, `Average`, or `Weak`
  - `Power.description` must be at least 20 characters long.


- JSON Responses 
 All routes return correctly formatted JSON for easy API consumption

- Seeding 
 Seed file to populate the database with 10 heroes, 4 powers, and initial hero-powers


### Installation & Setup ###

1. Clone the repository
- git clone <your-repo-url>
- cd Superheroes

2. Installing dependencies 
- Pipenv install 
- Pipenv shell

3. Run migrations 
- flask db init 
- flask db migrate -m "Initial migration"
- flask db upgrade

4. Seed the database
- python seed.py

5. Run the Flask server on port 5555
- python app.py


### ROUTES ###

- GET /heroes: 
  Returns 10 heroes with id, name, super_name only

- GET /heroes/:id
  Returns hero + nested hero_powers with nested power

- GET /powers 
  Returns 4 powers with id, name, description

- GET /powers/:id 
  Returns single power or {"error": "Power not found"} if ID invalid

- PATCH /powers/:id 
  Returns updated power JSON - errors if description <20 characters 

- POST /hero_powers	
  Returns nested hero + power JSON - errors if strength invalid



## AUTHOR ##
Michelle Nyagaka 
michelle.nyagaka@student.moringaschool.com 


### License ###
This project is for educational purposes as part of Moringa School weekly code challenge 
