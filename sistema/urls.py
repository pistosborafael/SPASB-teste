from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "SPASB - Administração"
admin.site.site_title = "SPASB Painel"
admin.site.index_title = "Controle Financeiro da OSC"

urlpatterns = [
    path('admin/', admin.site.urls),

    path(
        'financeiro/',
        include('financeiro.urls')
    ),
]