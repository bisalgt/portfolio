from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse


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