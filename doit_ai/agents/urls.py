from django.urls import path
from .views import process_command

urlpatterns = [
    path('process/', process_command),
]
