from django.urls import path
from .views import agendar, index, API_Agendamentos

urlpatterns = [
    path('', index, name='index'),
    path('agendar/', agendar, name='agendar'),
    path('api/agendamentos/', API_Agendamentos, name='api_agendamentos'),
]
