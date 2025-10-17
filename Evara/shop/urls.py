from django.urls import path
from shop.views import dashboard, login_user, detail, profile_user, shop_page, logout_user, register_view, add_to_card

urlpatterns = [
    path('', dashboard, name="dashboard"),
    path('detail/', detail, name="detail"),
    path('profile/', profile_user, name="profile"),
    path('shop/', shop_page, name="shop"),
    path('login', login_user, name="login_user"),
    path('logout', logout_user, name="logout_user"),
    path('register/', register_view, name="register_user"),
    path('card/add/<int:product_id>/', add_to_card, name="add_card"),
]