from django.urls import path
from .views import index, agendar

urlpatterns = [
    path('', index, name='index'),
    path('agendar/', agendar, name='agendar'),
]
