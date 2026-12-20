
from django.urls import path

from .views import *
from rest_framework_simplejwt.views import  TokenObtainPairView , TokenRefreshView

urlpatterns = [
    path('register/', RegisterGenericAPI.as_view()),
    path('login/', TokenObtainPairView.as_view()),

    path('token/refresh/', TokenRefreshView.as_view())

]

