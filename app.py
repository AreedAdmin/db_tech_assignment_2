from flask import Flask, render_template, request, redirect, url_for
import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()
database_url = os.getenv("DATABASE_URL")

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# DATABASE MODELS

class Fighter(db.Model):
    __tablename__= 'fighters'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    belt = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer)
    height_cm = db.Column(db.Integer)
    weight_kg = db.Column(db.Float)

    def __repr__(self):
        return f"<Fighter {self.full_name}>"


#ROUTES

#build endpoint route
@app.route('/')
def hello_world():
    return render_template('index.html', title='Shehabs Tournament', message='Welcome to the Tournament!')

#our fighters route to list all records of our db
@app.route('/fighters')
def list_fighters():
    fighters = Fighter.query.all()
    fighter_count = Fighter.query.count()

    return render_template('fighters.html', title='All Fighters', fighters=fighters, count=fighter_count)

@app.route('/registration', methods=['GET', 'POST'])
def registration():
    if request.method == 'POST':
        full_name = request.form['full_name']
        email = request.form['email']
        belt = request.form['belt']
        age = request.form.get('age')
        height_cm = request.form.get('height_cm')
        weight_kg = request.form.get('weight_kg')
        

        new_fighter = Fighter(
            full_name=full_name,
            email=email,
            belt=belt,
            age=age,
            height_cm=height_cm,
            weight_kg=weight_kg)
        

        db.session.add(new_fighter)
        db.session.commit()
        
        return redirect(url_for('list_fighters'))
    
    return render_template('registration.html', title='Fighter Registration')


if __name__ == "__main__":
    app.run(debug=True)