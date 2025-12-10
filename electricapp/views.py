from django.shortcuts import render
from .models import Contact

# Create your views here.

def home(request):
    return render(request,'index.html')

def shop(request):
    return render(request,'shop.html')

def single(request):
    return render(request,'single.html')

def bestseller(request):
    return render(request,'bestseller.html')

def cart(request):
    return render(request,'cart.html')

def checkout(request):
    return render(request,'checkout.html')

def contact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        project=request.POST.get("project")
        subject=request.POST.get("subject")
        message=request.POST.get("message")
        phone=request.POST.get("phone")

        query=Contact(name=name,email=email,project=project,subject=subject,message=message,phone=phone)
        query.save()
        return render(request,'contact.html')


    return render(request,'contact.html')

def shoes(request):
    return render(request, 'shoes.html')

