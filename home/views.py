from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AgendamentoForm
from .models import Agendamento


def index(request):
    return render(request, 'home/index.html')


def agendar(request):
    form = AgendamentoForm(
        data=request.POST if request.method == 'POST' else None,
    )
    if request.method == 'POST' and form.is_valid():
        dados = form.cleaned_data
        if Agendamento.objects.filter(horario=dados["horario"]).exists():
            form.add_error(
                "horario",
                "Horário já ocupado. Por favor, escolha outro horário.",
            )
        else:
            Agendamento.objects.create(
                nome=dados["nome"],
                telefone=dados["telefone"],
                servico=dados["servico"],
                horario=dados["horario"],
            )
            messages.success(request, "Agendamento solicitado com sucesso.")
            return redirect('agendar')

    return render(
        request,
        "home/agendar.html",
        {
            "valores": {
                name: form[name].value() or ""
                for name in form.fields
            },
            "erros": {
                name: form[name].errors
                for name in form.fields
            },
        },
    )