from django.shortcuts import render
from .serializer import *
from rest_framework import generics , permissions



# Create your views here.


class RegisterGenericAPI(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes =  [permissions.AllowAny]

