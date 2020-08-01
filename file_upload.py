from flask import Flask, request, redirect, render_template, url_for
import os
from flask_wtf import FlaskForm, RecaptchaField
from flask_wtf.file import FileField, FileRequired, FileAllowed
from werkzeug.utils import secure_filename

app = Flask(__name__, instance_path='/home/bishal/Projects/portfolio')

app.config['SECRET_KEY'] = 'secret key value'
app.config['RECAPTCHA_PUBLIC_KEY'] = '6LeYIbsSAAAAACRPIllxA7wvXjIE411PfdB2gt2J'
app.config['RECAPTCHA_PRIVATE_KEY'] = '6LeYIbsSAAAAAJezaIq3Ft_hSTo0YtyeFG-JgRtu'
class PhotoForm(FlaskForm):
    photo = FileField(validators=[FileRequired(), FileAllowed(['jpg',], 'Jpg file only!!')])
    recaptcha = RecaptchaField()

@app.route('/')
def index():
    return 'Home Page!'

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    form = PhotoForm()
    print('here')
    print(app.instance_path)
    if request.method == 'POST':
        print('post req')
        print(form.validate(), form.validate_on_submit())
        if form.validate():
            print(form.photo)
    if form.validate_on_submit():
        print('validated')
        f = form.photo.data
        print(f)
        filename = secure_filename(f.filename)
        f.save(os.path.join(
            app.instance_path, 'photos', filename
        ))
        return redirect(url_for('index'))

    return render_template('upload.html', form=form)