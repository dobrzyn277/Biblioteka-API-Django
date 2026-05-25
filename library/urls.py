from django.urls import path
from .views import AuthorViewSet, BookViewSet

urlpatterns = [
    path('authors', AuthorViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('authors/<int:pk>', AuthorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('books', BookViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('books/<int:pk>', BookViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
]