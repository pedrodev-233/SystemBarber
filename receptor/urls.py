from django.urls import path
from .views import login_barber

urlpatterns = [
    path('', login_barber, name='login_barber'),
]

