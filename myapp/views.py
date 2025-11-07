from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Hello Django home")

def profile(request):
    return HttpResponse("Hello Django profile")

def dashboard(request):
    return HttpResponse("Hello Django dashboard")

def about(request):
    return render(request,'myabout.html')




    

