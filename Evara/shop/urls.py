from django.urls import path
from .views import dashboard, login_user, detail, profile_user, shop_page, logout_user, register_view

urlpatterns = [
    path('', dashboard, name="dashboard"),
    path('detail/', detail, name="detail"),
    path('profile/', profile_user, name="profile"),
    path('shop/', shop_page, name="shop"),
    path('login', login_user, name="login_user"),
    path('logout', logout_user, name="logout_user"),
    path('register/', register_view, name="register_user")
]