from django.contrib import admin
from django.urls import path
from pracownicy.views import lista_plac, dodaj_pracownika, usun_pracownika, edytuj_pracownika

urlpatterns = [
    path('admin/', admin.site.urls),
    path('lista/', lista_plac, name='lista_plac'),
    path('dodaj/', dodaj_pracownika),
    path('usun/<int:id>/', usun_pracownika, name='usun_pracownika'),
    path('edytuj/<int:id>/', edytuj_pracownika, name='edytuj_pracownika'),
]