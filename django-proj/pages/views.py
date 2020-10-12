from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from .forms import UserCreateForm, UserChForm, PhoneForm
from .models import Phone


def home_page_view(request):
    print(Phone.objects.all())
    return render(request, 'home.html')


def phone_save(request):
    form = PhoneForm()
    if request.method=='POST':
        form = PhoneForm(request.POST)
        print(form)
        if form.is_valid():
            print('valid', request.POST['phone_number'], type(request.POST['phone_number']))
            form.save()
            return redirect(reverse('home'))
        else:
            print('Not valid')
    return render(request, 'phone_save.html', {'form': form})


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