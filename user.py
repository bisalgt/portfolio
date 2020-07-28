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
    # request.cookies['csrf_token'] = generate_token()
    
    print('begining of request', request.cookies, '-----')
    if request.method == "POST":
      #   print(request.sessions)
      #  print(dir(request))
        print('form data---------', request.form)
        print(request.form['csrf_token'],  request.cookies['csrf_token'], 'cookie data')
        if request.form['csrf_token'] != request.cookies['csrf_token']:
            # abort('403')
            # abort(Response('error occured'))
            print(request.form['csrf_token'], request.cookies,'----')
            resp = make_response('invalid token for validation', 403)
            resp.delete_cookie('csrf_token')
            return resp
        resp = make_response(redirect(url_for('home')))
        resp.delete_cookie('csrf_token')
        return resp
    resp = make_response(render_template('login.html'))
    token = generate_token()
    resp.set_cookie('csrf_token', token)
    print('end of get req', '----', token)
    # print(dir(resp))
    return resp


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/logout')
def logout():
    return 'logout'
