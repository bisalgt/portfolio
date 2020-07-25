from flask import Flask, render_template, redirect


from portfolio_proj import app


@app.route('/')
def register():
    print('here')
    return 'register page'
