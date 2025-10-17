from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from shop.models import Product, Category
from shop.forms import RegisterForm
from .card import Cart
# Create your views here.

def dashboard(request):
    categories = Category.objects.all()
    cart = Cart(request)
    context = {
        "categories": categories,
        "cart_count": cart.get_count
    }
    return render(request, "shop/index.html", context=context)

def detail(request):
    return render(request, "shop/detail.html")

@login_required()
def profile_user(request):
    return render(request, "shop/account.html")


def shop_page(request):
    return render(request, "shop/shop.html")