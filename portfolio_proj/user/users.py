from flask import Flask, render_template, redirect, request
from werkzeug.security import generate_password_hash, check_password_hash

from portfolio_proj import app

from portfolio_proj.db_connection import get_db, close_db

@app.route('/')
def show_users():
    cur, conn = get_db()
    cur.execute('SELECT * FROM my_user;')
    users= cur.fetchall()
    close_db()
    print('here')
    return str(users)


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
