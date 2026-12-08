from django.shortcuts import redirect, render

from .forms import AgendamentoForm
from .models import Agendamento


def index(request):
    return render(request, 'home/index.html')


def agendar(request):
    form = AgendamentoForm(request.POST or None)
    
    if request.method == 'POST':
        if form.is_valid():
            form.save()

        dados = form.cleaned_data
        if Agendamento.objects.filter(horario=dados["horario"]).exists():
            form.add_error(
                "horario",
                "Horário já ocupado. Por favor, escolha outro horário.",
            )

    return render(
        request,
        "home/agendar.html", {"valores": {
                name: form[name].value() or ""
                for name in form.fields },
            "erros": {
                name: form[name].errors
                for name in form.fields
            },
        },
    )