from django import forms
from .models import Pracownik

class PracownikForm(forms.ModelForm):
    class Meta:
        model = Pracownik
        # Pytamy tylko o te 3 rzeczy. Netto policzy się samo!
        fields = ['imie', 'stanowisko', 'brutto']