from django.urls import path
from .views import TaskAPI

urlpatterns = [
    path('', TaskAPI.as_view()),
    path('tasks/<int:pk>/', TaskAPI.as_view(), name='task-detail'),
    path('tasks/', TaskAPI.as_view(), name='tasks'),
]