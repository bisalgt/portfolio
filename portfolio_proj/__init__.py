from flask import Flask

app = Flask(__name__)

import portfolio_proj.user.users

app.config['SECRET_KEY'] = 'this is secret key'
