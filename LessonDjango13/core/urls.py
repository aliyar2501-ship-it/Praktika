from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.manual_pagination_view, name='manual_posts'),
]