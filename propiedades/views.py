from django.shortcuts import render, redirect
from .models import Propiedad
from .forms import PropiedadForm

def lista_propiedades(request):
    data = Propiedad.objects.select_related('propietario')
    return render(request, 'propiedades/lista.html', {'propiedades': data})

def crear_propiedad(request):
    form = PropiedadForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_propiedades')
    return render(request, 'propiedades/form.html', {'form': form})
