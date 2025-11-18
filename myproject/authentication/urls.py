from django.urls import path
from .views import register_user, profile , login_user

urlpatterns = [
    path("register/", register_user, name="register"),
    path("profile/", profile, name="profile"),
    path("login/" , login_user , name='login')
]
