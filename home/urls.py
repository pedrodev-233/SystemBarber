from django.urls import path
from .views import agendar, index, superuser_dashboard

urlpatterns = [
    path('', index, name='index'),
    path('agendar/', agendar, name='agendar'),
]
