from flask import Flask, request, redirect, render_template, url_for

from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from werkzeug.utils import secure_filename

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret key value'

class PhotoForm(FlaskForm):
    photo = FileField(validators=[FileRequired()])

@app.route('/')
def index():
    return 'Home Page!'

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    form = PhotoForm()
    print('here')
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