from django.db.models.base import ModelBase
from django.shortcuts import render,redirect
from rest_framework.generics import ListCreateAPIView
from rest_framework.serializers import  *
from rest_framework.response import  Response
from rest_framework import generics
from lib_api.serializer import *
from .models import *
from rest_framework import generics


from rest_framework.views import APIView
from  rest_framework import viewsets


from rest_framework.routers import DefaultRouter

# Create your views here.

#class based api
class GenreAPIView(APIView):
    def get(self,request):
        queryset = Genre.objects.all()
        serializer = GenreSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = GenreSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class GenreDetailAPIView(APIView):
    serializer_class = GenreSerializer


    def get(self,request,pk):
        queryset = Genre.objects.get(pk=pk)
        serializer = GenreSerializer(queryset)
        return Response(serializer.data)

    def put(self,request,pk):
        queryset = Genre.objects.get(pk =pk )
        serializer = GenreSerializer(queryset, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self,request,pk):
        queryset = Genre.objects.get(pk=pk)
        queryset.delete()
        return redirect('/api/genre/')





#generics api
class AuthorGenericsAPI(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class AuthorDetailGenericsAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


#model view set api

class ShelfViewSet(viewsets.ModelViewSet):
    queryset = Shelf.objects.all()
    serializer_class = ShelfSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer





