from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .forms import CustomLogin 


urlpatterns = [
    path('register/',views.Register.as_view(),name='register'),
    path('',auth_views.LoginView.as_view(template_name='register/login.html',authentication_form=CustomLogin),name='login'),
    path('logout/',auth_views.LogoutView.as_view(next_page='login'),name='logout'),
    path('login_filter/',views.login_filter,name='login_filter'),



]