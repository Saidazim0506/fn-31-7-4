from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from shop.models import Product
from .forms import RegisterForm
from django.contrib.auth.models import User

# Create your views here.

def dashboard(request):
    products = Product.objects.all()
    context = {
        "products": products
    }
    return render(request, "shop/index.html", context=context)

def detail(request):
    return render(request, "shop/detail.html")

@login_required()
def profile_user(request):
    return render(request, "shop/account.html")


def shop_page(request):
    return render(request, "shop/shop.html")


def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

    return render(request, "shop/login.html")


def logout_user(request):
    logout(request)
    return redirect("dashboard")


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            username=form.cleaned_data['username'],
            email=form.cleaned_data['email'],
            first_name=form.cleaned_data['first_name'],
            last_name=form.cleaned_data['last_name'],
            password=form.cleaned_data['password1']

            user = User.(first_name=first_name, last_name=last_name, username=username, email=email, password=password)
            user.set_password(password)

            user.save()
            return redirect("login_user")

        else:
            data = {
            "path": 'Register',
            "form": form
            }

            return render(request, 'register.html', context=data)
    form = RegisterForm()
    data = {
        "path": 'Register',
        "form": form
    }

    return render(request, 'register.html', context=data)