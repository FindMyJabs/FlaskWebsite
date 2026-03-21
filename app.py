from flask import Flask, render_template, request, session
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length
from flask_bootstrap import Bootstrap
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
bootstrap = Bootstrap(app)
app.config['SECRET_KEY'] = "Change this if actually deployed seriously" #TODO: Fix
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.sqlite3'
db = SQLAlchemy(app)

technologies = [
    { "name": "HTML", "taught": "Autumn semester", "description": "HTML is the standard markup language for creating Web pages." },
    { "name": "CSS", "taught": "Autumn semester", "description": "CSS is a language that describes the style of an HTML document." },
    { "name": "JavaScript", "taught": "Spring semester", "description": "JavaScript is the programming language of HTML and the Web because it runs in all modern browsers." },
    { "name": "Python/Flask", "taught": "Spring semester", "description": "Flask is a popular server side framework for writing web applications in Python." },
    { "name": "SQL", "taught": "Spring semester", "description": "SQL is a standard language for storing, manipulating and retrieving data in databases." },
    { "name": "Perl", "taught": "Aaaaaah please no!", "description": "What is this, 1999?" }
]

vaccines = [
    { "name": "MMR", "minage": 1, "maxage": 99, "description": "Treats against measles, mumps and rubella." },
    { "name": "MenACWY", "minage": 14, "maxage": 25, "description": "Treats against Meningitis strains A, C, W and Y." },
    { "name": "HPV", "minage": 12, "maxage": 25, "description": "Only given to men born after 2007." },
    { "name": "Td/IPV", "minage": 14, "maxage": 99, "description": "You can receive this booster later on in life if you are at higher risk of any of these viruses." },
    { "name": "Flu vaccine", "minage": 2, "maxage": 99, "description": "Optional, but recommended." },
    { "name": "Covid vaccine", "minage": 1, "maxage": 99, "description": "Only offered to vulnerable people now." }
    
]

class VaccineDatabase(db.Model):
    __tablename__ = 'vaccines'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), index=True, unique=True)
    minage = db.Column(db.Integer)
    # maxage = db.Column(db.Integer)
    description = db.Column(db.Text)

class OpinionForm(FlaskForm):
    opinion = StringField('Your Opinion: ',validators = [DataRequired(),Length(min=0,max=100)])
    submit = SubmitField('Submit')

@app.route('/')
def galleryPage():
    return render_template('index.html',technologies = technologies)

@app.route('/results/<int:techId>',methods=['GET','POST'])
def singleProductPage(techId):
    form = OpinionForm()
    if form.validate_on_submit():
        return render_template('SingleTechOpinion.html', technology = technologies[techId],opinion = form.opinion.data)
    else:
        return render_template('SingleVaccine.html', technology = technologies[techId], form = form)

if __name__ == '__main__':
    app.run(debug=True)
