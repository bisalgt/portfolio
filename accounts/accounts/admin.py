from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.conf import settings

from .models import User
from .forms import CustomUserChangeForm, CustomUserCreationForm


class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = settings.AUTH_USER_MODEL


admin.site.register(User, CustomUserAdmin)