from django.shortcuts import render
from .models import Pacjent, Wizyta

def wizyta(request):
    ilosc = Wizyta.objects.count()
    pacjenci = Pacjent.objects.all()
    return render(request, 'wizyta.html', {"ilosc": ilosc, "pacjenci": pacjenci})