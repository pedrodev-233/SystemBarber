from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AgendamentoForm

# Create your views here.
def index(request):
    return render(request, 'home/index.html')

def agendar(request):
    form = AgendamentoForm(
        data=request.POST if request.method == 'POST' else None,
    )
    if request.method == 'POST' and form.is_valid():
        form.save()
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