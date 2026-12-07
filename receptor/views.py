from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from home.models import Agendamento


def login_view(request):
    form = AuthenticationForm(request=request)

    if request.method == 'POST':
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_superuser:
                login(request, user)
                return redirect('superuser_dashboard')
            form.add_error(None, 'Acesso exclusivo para superusuários.')

    return render(request, 'receptor/login.html', {'form': form})

@user_passes_test(lambda user: user.is_superuser, login_url='login_barber')
def dashboard_barber(request):
    agendamentos = Agendamento.objects.all()
    return render(
        request,
        'receptor/dashboard_barber.html',
        {'agendamentos': agendamentos},
    )


@user_passes_test(lambda user: user.is_superuser, login_url='login_barber')
@require_POST
def agendamento_realizado(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, pk=agendamento_id)
    agendamento.delete()
    messages.success(request, "Agendamento marcado como realizado.")
    return redirect('superuser_dashboard')