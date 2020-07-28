from flask import Flask , g, render_template, redirect, request, make_response, url_for, abort, Response

app = Flask(__name__)


import random
import string


def generate_token():
    characters = string.ascii_letters + string.digits
    random_str = "".join(random.choices(characters, k=50))
    return random_str


@app.route('/')
def home():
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
        resp = make_response(redirect(url_for('home')))
        resp.delete_cookie('csrf_token')
        return resp
    token = generate_token()
    resp = make_response(render_template('login.html', csrf_token=token))
    
    resp.set_cookie('csrf_token', token)
    
    print('end of get req', '----', token)
    return resp


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/logout')
def logout():
    return 'logout'
