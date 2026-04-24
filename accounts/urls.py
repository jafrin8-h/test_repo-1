from django.urls import path
from . import views


urlpatterns=[
    path('signup/',views.signup_func,name="signup_func"),
    path('login/', views.login_func, name='login_func'),
    path('logout/', views.logout_func, name='logout_func'),

]