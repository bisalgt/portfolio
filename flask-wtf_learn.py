from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired

from flask import Flask, render_template,request, redirect, url_for

app = Flask(__name__)

app.config['SECRET_KEY'] = 'sth secret'


class MyForm(FlaskForm):
    name = StringField('name', validators=[DataRequired()])


@app.route('/')
def index():
    return 'hello world bishal'


@app.route('/submit', methods=['GET', 'POST'])
def submit():
    form = MyForm()
    if form.validate_on_submit():
        print(form.name.data)
        return redirect(url_for('index'))
    return render_template('flask_wtf.html', form=form)