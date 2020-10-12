from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

from .models import Phone


class UserCreateForm(UserCreationForm):
    model = User
    class Meta(UserCreationForm.Meta):
        fields = ['username', 'first_name', 'last_name', 'email','groups']


from django.forms import ModelForm


class UserChForm(ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = '__all__'