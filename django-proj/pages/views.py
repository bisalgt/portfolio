from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from .forms import UserCreateForm, UserChForm
from django.urls import reverse
from django.contrib.auth.decorators import login_required


def home_page_view(request):
    return render(request, 'home.html')


def register(request):
    form = UserCreateForm()
    if request.method == 'POST':
        print(dir(request))
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('home'))
    return render(request, 'register.html', {'form': form})


def update_user(request):
    if request.user.is_authenticated:
        user = request.user
        form = UserChForm(request.POST or None, instance=user)
        if request.method=="POST":
            if form.is_valid():
                form.save()
                return redirect(reverse('user_detail'))
        return render(request, 'update_user.html', {'form': form})


@login_required
def user_detail(request):
    if request.user.is_authenticated:
        return render(request, 'user_detail.html')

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