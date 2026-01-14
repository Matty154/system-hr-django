from django.shortcuts import render, redirect, get_object_or_404
from .models import Pracownik
from .forms import PracownikForm

def lista_plac(request):
    pracownicy = Pracownik.objects.all()
    return render(request, 'lista.html', {'pracownicy': pracownicy})

def dodaj_pracownika(request):
    if request.method == "POST":
        form = PracownikForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_plac')
    else:
        form = PracownikForm()
    return render(request, 'dodaj.html', {'form': form})

def usun_pracownika(request, id):
    pracownik = get_object_or_404(Pracownik, pk=id)
    if request.method == "POST":
        pracownik.delete()
        return redirect('lista_plac')
    return render(request, 'potwierdz_usuniecie.html', {'pracownik': pracownik})

# --- NOWOŚĆ: Funkcja Edycji ---
def edytuj_pracownika(request, id):
    pracownik = get_object_or_404(Pracownik, pk=id)
    
    if request.method == "POST":
        form = PracownikForm(request.POST, instance=pracownik)
        if form.is_valid():
            form.save()
            return redirect('lista_plac')
    else:
        form = PracownikForm(instance=pracownik)

    return render(request, 'edytuj.html', {'form': form})