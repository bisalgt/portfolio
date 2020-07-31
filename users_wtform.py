from wtforms import Form, BooleanField, StringField, PasswordField, validators

class RegistrationForm(Form):
    username = StringField('Username', [validators.Length(min=4, max=25)])
    email = StringField('Email Address', [validators.Length(min=6, max=35)])
    password = PasswordField('New Password', [
        validators.DataRequired(),
        validators.EqualTo('confirm', message='Passwords must match')
    ])
    confirm = PasswordField('Repeat Password')
    accept_tos = BooleanField('I accept the TOS', [validators.DataRequired()])


class User(object):
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password
        print(f'{self.username} has {self.email}')



app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm(request.form)
    if request.method == 'POST' and form.validate():
        print(form.username, form.email, form.password)
        # user = User(form.username.data, form.email.data, form.password.data)
        return redirect(url_for('login'))
    return render_template('register.html', form=form)