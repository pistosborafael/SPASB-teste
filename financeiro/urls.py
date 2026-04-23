from django.urls import path
from .views import relatorio_mensal

urlpatterns = [
    path(
        'relatorio/',
        relatorio_mensal,
        name='relatorio_mensal'
    ),
]