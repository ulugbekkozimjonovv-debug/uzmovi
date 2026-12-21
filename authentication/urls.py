from django.urls import path

from .views import register, sign_in, sign_out


urlpatterns = [
    path('login/', sign_in, name='login'),
    path('logout/', sign_out, name='logout'),
    path('register/', register, name='register'),
]
