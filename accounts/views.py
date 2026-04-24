from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.

def signup_func(request):
    if request.method=='POST':
        print("submit signup from....")
        
        first_name=request.POST.get('first_name')
        print(first_name)
        last_name=request.POST.get('last_name')
        print(last_name)
        email=request.POST.get('email')
        print(email)
        username=request.POST.get('username')
        print(username)
        password=request.POST.get('password')
        print(password) 
        confirm_password=request.POST.get('confirm_password')
        print(confirm_password) 
        
        


        if password !=confirm_password:
            messages.error(request,"password does not match !")
            return redirect('signup_func')
        
        if User.objects.filter(username = username).exists():
            messages.error(request,"username Already Exists !")
            return redirect('signup_func')
        
        if User.objects.filter(email= email).exists():
            messages.error(request,"Email Already Exists!")
            return redirect('signup_func')
        

        user= User.objects.create_user(

            username = username,
            email = email,
            password = password,
            first_name = first_name,
            last_name = last_name,
        )
        user.save()

        messages.success(request,"Account Created Successfully")
        return redirect('signup_func')
    else:
        return  render(request,"signup_page.html")  


def login_func(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful!")
            return redirect('index')  # Redirect to home page or dashboard
        else:
            messages.error(request, "Invalid username or password!")
            return redirect('login_func')
    else:
        return render(request, "login_page.html")  


def logout_func(request):
    logout(request)
    messages.success(request, "You have been logged out successfully!")
    return redirect('index')