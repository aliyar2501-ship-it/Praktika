from django.urls import path
from . import views

urlpatterns = [
    path('tasks-form/', views.create_task_with_form, name='task_list_form'),
]