from voice.views import voice_input
from django.urls import path


urlpatterns = [
    path('api/voice/', voice_input),
]