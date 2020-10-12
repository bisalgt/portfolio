from django.urls import path

from pages.views import home_page_view, login_view,\
 logout_view, register, update_user, user_detail, phone_save

urlpatterns = [
    path('', home_page_view, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register, name='register'),
    path('update/', update_user, name='update'),
    path('detail/', user_detail, name='user_detail'),
    path('phone/', phone_save, name='phone_save')
]


