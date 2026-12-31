
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import CarForm
from .models import Car


# WELCOME PAGE
def welcome(request):
    return render(request, 'welcome.html')


# REGISTER PAGE

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, 'cars/register.html')


# LOGIN PAGE
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'cars/login.html')


# LOGOUT
@login_required(login_url='login')
def user_logout(request):
    logout(request)
    return redirect('welcome')


# HOME PAGE
@login_required(login_url='login')
def home(request):
    all_cars = Car.objects.all()
    return render(request, 'cars/home.html', {'cars': all_cars})


# CAR DETAILS
@login_required(login_url='login')
def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'cars/car_details.html', {'car': car})


# SELL CAR
@login_required(login_url='login')
def sell_car(request):
    form = CarForm()

    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'cars/sell_car.html', {'form': form})


# ABOUT PAGE
@login_required(login_url='login')
def about(request):
    return render(request, 'cars/about.html')


# CONTACT PAGE
@login_required(login_url='login')
def contact(request):
    return render(request, 'cars/contact.html')
