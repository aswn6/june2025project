from django.urls import path
from Webapp import views

urlpatterns=[
    path('home_page/',views.home_page,name="home_page"),
    path('about/',views.about,name="about"),
    path('contact/',views.contact,name="contact"),
    path('popular/',views.popular_destinations,name="popular"),
    path('checkout/',views.checkout,name="checkout"),
    path('filtered/<trip_id>',views.filtered,name="filtered"),
    path('single_page/<int:trp_id>',views.single_page,name="single_page"),


    path('sign_in/',views.sign_in,name="sign_in"),
    path('sign_up/',views.sign_up,name="sign_up"),
    path('save_signup/',views.save_signup,name="save_signup"),
    path('user_login/',views.user_login,name="user_login"),
    path('user_logout/',views.user_logout,name="user_logout"),

    path('save_contact/',views.save_contact,name="save_contact"),

    path('cart_page/',views.cart_page,name="cart_page"),
    path('save_cart/',views.save_cart,name="save_cart"),

    path('payment_page/',views.payment_page,name="payment_page"),

    path('save_checkout/',views.save_checkout,name="save_checkout"),

]