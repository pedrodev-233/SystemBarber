from django.urls import path
from .views import agendar, index

urlpatterns = [
    path('', index, name='index'),
    path('agendar/', agendar, name='agendar'),
]