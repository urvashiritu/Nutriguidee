from flask import Flask, render_template, request
from models import db, Food, FoodNutrient, Nutrient

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///foods.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/')
def index():
    foods = Food.query.all()
    return render_template('index.html', foods=foods)

@app.route('/nutrients')
def show_nutrients():
    query = request.args.get('q')

    food_nutrients = db.session.query(
        Food.name.label('food_name'),
        Nutrient.name.label('nutrient_name'),
        FoodNutrient.amount,
        Nutrient.unit
    ).join(FoodNutrient, Food.id == FoodNutrient.food_id)\
     .join(Nutrient, Nutrient.id == FoodNutrient.nutrient_id)

    if query:
        food_nutrients = food_nutrients.filter(Food.name.ilike(f'%{query}%'))

    food_nutrients = food_nutrients.all()
    return render_template('nutrients.html', food_nutrients=food_nutrients, query=query)

if __name__ == '__main__':
    app.run(debug=True)
