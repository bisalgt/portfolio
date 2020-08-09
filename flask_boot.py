from flask import Flask, render_template, url_for
from flask_bootstrap import Bootstrap

app = Flask(__name__)
Bootstrap(app)


@app.route('/<name>')
def index(name):
    #print(url_for('index'))
    # print(url_for('index', _external=True))
    print(url_for('index', name='bishal', _external=True))
    return render_template('user.html')

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500


@app.route('/')
def home():
    return render_template('base.html')