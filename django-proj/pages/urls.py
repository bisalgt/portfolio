from django.urls import path

from pages.views import home_page_view, login_view, logout_view, register

urlpatterns = [
    path('', home_page_view, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register, name='register'),
]


