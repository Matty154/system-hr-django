from django.contrib import admin
from .models import Pracownik

# To tworzy ładną tabelkę w panelu admina
@admin.register(Pracownik)
class PracownikAdmin(admin.ModelAdmin):
    list_display = ('imie', 'stanowisko', 'brutto', 'netto')