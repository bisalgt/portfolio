from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class UserCreateForm(UserCreationForm):
    model = User
    class Meta(UserCreationForm.Meta):
        fields = ['username', 'first_name', 'last_name', 'email','groups']


from django.forms import ModelForm


class UserChForm(ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')