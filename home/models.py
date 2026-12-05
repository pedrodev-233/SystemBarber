from django.db import models


class Agendamento(models.Model):
    SERVICOS = [
        ("corte_masculino", "Corte masculino"),
        ("corte_degrade", "Corte Degradê"),
        ("corte_barba", "Corte + Barba"),
    ]

    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    servico = models.CharField(max_length=30, choices=SERVICOS)
    horario = models.DateTimeField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["horario"]

    def __str__(self):
        return f"{self.nome} — {self.get_servico_display()} — {self.horario:%d/%m/%Y %H:%M}"
