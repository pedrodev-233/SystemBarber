from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Agendamento",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("nome", models.CharField(max_length=100)),
                ("telefone", models.CharField(max_length=20)),
                (
                    "servico",
                    models.CharField(
                        choices=[
                            ("corte_masculino", "Corte masculino"),
                            ("corte_degrade", "Corte Degradê"),
                            ("corte_barba", "Corte + Barba"),
                        ],
                        max_length=30,
                    ),
                ),
                ("horario", models.DateTimeField()),
                ("criado_em", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["horario"]},
        ),
    ]
