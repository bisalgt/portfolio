#! /home/bishal/Projects/portfolio/env/bin/python


from flask import Flask, render_template, redirect, url_for, request


from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FileField, SubmitField
from wtforms.validators import DataRequired, InputRequired
from flask_wtf.file import FileField, FileRequired, FileAllowed

from db_conn import get_db, close_db


app = Flask(__name__)

app.config['SECRET_KEY'] = 'a secret key'
app.config['FLASK_DEBUG'] = 1

class PostForm(FlaskForm):
    title = StringField('title', validators=[InputRequired()])
    content = TextAreaField('text', validators=[InputRequired()])
    submit = SubmitField('submit')


@app.route('/')
def home():
    return 'home page'


@app.route('/create', methods=['GET', 'POST'])
def create_post():
    form = PostForm()
    if form.validate_on_submit():
        title = form.title.data
        cur, conn = get_db()
        content = form.content.data

        cur.execute('INSERT INTO posts (title, content ) VALUES (%s, %s)', (title, content))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    return render_template('create_post.html', form=form)


@app.route('/<int:id>/update', methods=['GET', 'POST'])
def update_post(id):
    print(dir(request))
    return f'the id is {id}'
    


@app.route('/id', methods=['GET', 'POST'])
def detail_post():
    pass





@app.route('/register', methods=['GET', 'POST'])
def register():
    print('here get')
    if request.method=='POST':
        print('inside post')
        print(request.form)
        name = request.form['name']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        confirm_password = check_password_hash(password, request.form['confirm_password'])
        print(password, confirm_password)
        if not confirm_password:
            return 'password didnot match'
        print(name, email, password)
    return render_template('user/register.html')




if __name__ == '__main__':
    app.run()