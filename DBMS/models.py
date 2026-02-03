from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Food(db.Model):
    __tablename__ = 'foods'
    id = db.Column(db.Integer, primary_key=True)
    fdc_id = db.Column(db.Integer, unique=True)  # Added fdc_id field
    name = db.Column(db.String(255), nullable=False)
    serving_size = db.Column(db.String(100))
    image_url = db.Column(db.String(500))  # New field for image URL

    nutrients = db.relationship('FoodNutrient', back_populates='food')

    def __repr__(self):
        return f'<Food {self.name}>'

class Nutrient(db.Model):
    __tablename__ = 'nutrients'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    unit = db.Column(db.String(20), nullable=False)

    foods = db.relationship('FoodNutrient', back_populates='nutrient')

    def __repr__(self):
        return f'<Nutrient {self.name}>'

class FoodNutrient(db.Model):
    __tablename__ = 'food_nutrients'
    food_id = db.Column(db.Integer, db.ForeignKey('foods.id'), primary_key=True)
    nutrient_id = db.Column(db.Integer, db.ForeignKey('nutrients.id'), primary_key=True)
    amount = db.Column(db.Float, nullable=False)

    food = db.relationship('Food', back_populates='nutrients')
    nutrient = db.relationship('Nutrient', back_populates='foods')

    def __repr__(self):
        return f'<FoodNutrient {self.food.name} - {self.nutrient.name}>'
