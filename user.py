from flask import Flask , g, render_template, redirect, request, make_response, url_for, abort, Response, flash
from werkzeug.security import check_password_hash, generate_password_hash

from user_db import db

app = Flask(__name__)
app.secret_key = b'this is skey'


import random
import string


def generate_token():
    characters = string.ascii_letters + string.digits
    random_str = "".join(random.choices(characters, k=50))
    return random_str


@app.route('/')
def home():
    flash('home page')
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    print(request.cookies, 'begining of req')
    if request.method == "POST":
        print(request.form, 'beginig of post', request.cookies)
        if request.form['csrf_token'] != request.cookies['csrf_token']:
            resp = make_response('invalid token for validation', 403)
            resp.delete_cookie('csrf_token')
            return resp
        cur, conn = db()
        username = request.form['username']
        password = request.form['password']
        print(password)
        cur.execute('SELECT * FROM new_users WHERE username = %s', (username, ))
        users = cur.fetchone()
        # print(dir(conn))
        print()
        print(users[3],'-------')
        if check_password_hash(users[3], password):
            flash('pasword matched')
        else:
            flash('not match password')

        resp = make_response(redirect(url_for('home')))
        resp.delete_cookie('csrf_token')
        return resp
    token = generate_token()
    resp = make_response(render_template('login.html', csrf_token=token))
    
    resp.set_cookie('csrf_token', token)
    
    print('end of get req', '----', token)
    return resp


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username  = request.form['username']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])
        print('pasword', password)
        confirm_password = request.form['confirm_password']
        if request.form['password'] != request.form['confirm_password']:
            flash('password field didnot match')
            print(request.form)
            request.form = None
            return redirect(url_for('register'))
        cur, conn = db()
        cur.execute('INSERT INTO new_users (username, email, password) VALUES(%s, %s, %s)', (username, email, password))
        conn.commit()
        conn.close()
        flash(f'successfully created new user {username}')
        return redirect(url_for('home'))
    return render_template('register.html')


@app.route('/logout')
def logout():
    return 'logout'
