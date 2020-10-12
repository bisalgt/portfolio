from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse

from .forms import CustomUserCreationForm


def home(request):
    return render(request, 'home.html')





def user_login(request):
    if request.method=='POST':
        user = authenticate(username=request.POST['username'], password=request.POST['password'])
        if user is not None:
            login(request, user)
            return redirect(reverse('home'))
    return render(request, 'login.html')



def user_logout(request):
    if request.user.is_authenticated:
        logout(request)
        print(request.user, 'logged out successfully')
    else:
        print('No authenticated users logged in!!')
    return redirect(reverse('home'))


def user_register(request):
    form = CustomUserCreationForm()
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            print(request.POST)
            form.save()
            print('user registerd successfully')
            return redirect(reverse('login'))
    return render(request, 'register.html', {'form': form})