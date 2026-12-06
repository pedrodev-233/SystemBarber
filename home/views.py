from itertools import groupby

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db.models.functions import TruncDate
from django.shortcuts import redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response    

from .models import Agendamento

# Create your views here.
def index(request):
    return render(request, 'home/index.html')

def agendar(request):
    valores = {"nome": "", "telefone": "", "servico": "", "horario": ""}
    erros = {}

    if request.method == "POST":
        valores = {
            campo: request.POST.get(campo, "").strip()
            for campo in valores
        }

        if not valores["nome"]:
            erros["nome"] = "Informe seu nome."
        elif len(valores["nome"]) > 100:
            erros["nome"] = "O nome deve ter até 100 caracteres."

        if not valores["telefone"]:
            erros["telefone"] = "Informe seu telefone."
        elif len(valores["telefone"]) > 20:
            erros["telefone"] = "O telefone deve ter até 20 caracteres."

        servicos_validos = {codigo for codigo, _ in Agendamento.SERVICOS}
        if valores["servico"] not in servicos_validos:
            erros["servico"] = "Selecione um serviço válido."

        horario = parse_datetime(valores["horario"])
        if horario is None:
            erros["horario"] = "Informe uma data e horário válidos."
        elif timezone.is_naive(horario):
            horario = timezone.make_aware(
                horario,
                timezone.get_current_timezone(),
            )

        if not erros:
            Agendamento.objects.create(
                nome=valores["nome"],
                telefone=valores["telefone"],
                servico=valores["servico"],
                horario=horario,
            )
            messages.success(
                request,
                "Solicitação registrada. Aguarde a confirmação da barbearia.",
            )
            return redirect("agendar")

    return render(
        request,
        "home/agendar.html",
        {"valores": valores, "erros": erros},
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def API_Agendamentos(request):
    dados = {
        'agendamentos':  Agendamento.objects.all()
    }

    return Response(dados)