from django.shortcuts import render
from django.db.models import Sum
from datetime import date
from .models import Entrada, Despesa


def relatorio_mensal(request):

    hoje = date.today()

    mes = request.GET.get("mes")
    ano = request.GET.get("ano")

    if not mes:
        mes = hoje.month

    if not ano:
        ano = hoje.year

    mes = int(mes)
    ano = int(ano)

    entradas = Entrada.objects.filter(
        data__month=mes,
        data__year=ano
    )

    despesas = Despesa.objects.filter(
        data__month=mes,
        data__year=ano
    )

    total_entradas = entradas.aggregate(
        Sum('valor_total')
    )['valor_total__sum'] or 0

    total_ong = entradas.aggregate(
        Sum('valor_ong')
    )['valor_ong__sum'] or 0

    total_vet = entradas.aggregate(
        Sum('valor_veterinaria')
    )['valor_veterinaria__sum'] or 0

    total_despesas = despesas.aggregate(
        Sum('valor')
    )['valor__sum'] or 0

    saldo = total_ong - total_despesas

    contexto = {

        "entradas": entradas,
        "despesas": despesas,
        "total_entradas": total_entradas,
        "total_ong": total_ong,
        "total_vet": total_vet,
        "total_despesas": total_despesas,
        "saldo": saldo,
        "mes": mes,
        "ano": ano,
    }

    return render(
        request,
        "financeiro/relatorio_mensal.html",
        contexto
    )

