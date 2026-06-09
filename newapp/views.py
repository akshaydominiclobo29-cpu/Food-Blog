from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def page1(request):
    return HttpResponse("Hello World!")

def home(request):
    return render(request, 'index.html')

def login(request):
    return render(request, 'login.html')

def main(request):
    return render(request, 'foodblog.html')

