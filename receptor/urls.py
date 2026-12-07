from django.urls import path
from .views import agendamento_realizado, dashboard_barber, login_view

urlpatterns = [
    path('', login_view, name='login_barber'),
    path('dashboard/', dashboard_barber, name='superuser_dashboard'),
    path(
        'dashboard/agendamento/<int:agendamento_id>/realizado/',
        agendamento_realizado,
        name='agendamento_realizado',
    ),
]

