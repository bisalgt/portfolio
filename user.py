from flask import Flask , g, render_template, redirect, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    print(request.form)
    print(request.cookies)

    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/logout')
def logout():
    return 'logout'
