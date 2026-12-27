from django.contrib import admin
from django.urls import path, include

from lib_api.views import *

router = DefaultRouter()
router.register('books',BookViewSet)
router.register('shelf', ShelfViewSet)
router.register('review' , ReviewViewSet)

router.register('loans', LoanViewSet)


urlpatterns = [

  path('genres/', GenreAPIView.as_view()),

  path('genres/<pk>/', GenreDetailAPIView.as_view()),

  path('author/' ,AuthorGenericsAPI.as_view()),

  path('author/<pk>/', AuthorDetailGenericsAPI.as_view()),


  path ("",include(router.urls)),





]