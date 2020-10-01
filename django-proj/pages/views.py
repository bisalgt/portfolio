from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.shortcuts import render, redirect

from django.urls import reverse


def home_page_view(request):
    return render(request, 'home.html')


def register(request):
    form = UserCreationForm()
    if request.method == 'POST':
        print(dir(request))
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('home'))
    return render(request, 'register.html', {'form': form})



def login_view(request):
    if request.method=="POST":
        print('inside post', request.POST)
        user = authenticate(username=request.POST.get('username'), password=request.POST.get('password'))
        if user is not None:
            login(request, user)
            return HttpResponse('<h1> successfully login </h1>')
        else:
            print('Unauthorized user', request.POST )
            return render(request, 'login.html')
    return render(request, 'login.html')



def logout_view(request):
    logout(request)
    return HttpResponse('<h1> successfully logout </h1>')