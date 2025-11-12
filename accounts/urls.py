from django.urls import path
from .views import *

urlpatterns = [
    path("accounts/register/", register, name = "register"),
    # profile
    path("accounts/profile/", profile_view, name = "profile"),
]
