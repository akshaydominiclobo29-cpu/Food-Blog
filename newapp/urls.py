from django.urls import path
from . import views

urlpatterns = [
    path('page1/', views.page1, name='page1'),
    path('home/', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('main/', views.main, name='main'),
]

