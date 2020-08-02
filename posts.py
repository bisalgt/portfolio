from flask import Flask, render_template, redirect, url_for, request


from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FileField, SubmitField
from wtforms.validators import DataRequired
from flask_wtf.file import FileField, FileRequired, FileAllowed



class PostForm(FlaskForm):
    title = StringField('title', validators=[DataRequired(),])