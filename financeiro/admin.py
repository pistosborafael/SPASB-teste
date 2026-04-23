from django.contrib import admin
from django.db.models import Sum
from datetime import date
from .models import Entrada, Despesa


@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):

    list_display = (
        'descricao',
        'tipo',
        'valor_total',
        'valor_ong',
        'valor_veterinaria',
        'data'
    )

    def changelist_view(self, request, extra_context=None):

        hoje = date.today()

        entradas_mes = Entrada.objects.filter(
            data__month=hoje.month,
            data__year=hoje.year
        ).aggregate(total=Sum('valor_total'))['total'] or 0

        ong_mes = Entrada.objects.filter(
            data__month=hoje.month,
            data__year=hoje.year
        ).aggregate(total=Sum('valor_ong'))['total'] or 0

        veterinaria_mes = Entrada.objects.filter(
            data__month=hoje.month,
            data__year=hoje.year
        ).aggregate(total=Sum('valor_veterinaria'))['total'] or 0

        despesas_mes = Despesa.objects.filter(
            data__month=hoje.month,
            data__year=hoje.year
        ).aggregate(total=Sum('valor'))['total'] or 0

        saldo_mes = ong_mes - despesas_mes

        extra_context = extra_context or {}
        extra_context['resumo_mes'] = {
            'entradas': entradas_mes,
            'ong': ong_mes,
            'veterinaria': veterinaria_mes,
            'despesas': despesas_mes,
            'saldo': saldo_mes
        }

        return super().changelist_view(request, extra_context=extra_context)


@admin.register(Despesa)
class DespesaAdmin(admin.ModelAdmin):

    list_display = (
        'descricao',
        'tipo',
        'valor',
        'data'
    )

from django.urls import reverse
from django.utils.html import format_html


class RelatorioAdminLink(admin.ModelAdmin):

    def changelist_view(self, request, extra_context=None):

        extra_context = extra_context or {}

        extra_context['relatorio_link'] = reverse(
            'relatorio_mensal'
        )

        return super().changelist_view(
            request,
            extra_context=extra_context
        )