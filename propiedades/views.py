from django.shortcuts import render, redirect, get_object_or_404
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

def editar_propiedad(request, id):
    propiedad = get_object_or_404(Propiedad, id=id)
    form = PropiedadForm(request.POST or None, instance=propiedad)

    if form.is_valid():
        form.save()
        return redirect('lista_propiedades')

    return render(request, 'propiedades/form.html', {'form': form})

def eliminar_propiedad(request, id):
    propiedad = get_object_or_404(Propiedad, id=id)

    if request.method == 'POST':
        propiedad.delete()
        return redirect('lista_propiedades')

    return render(request, 'propiedades/confirmar_eliminar.html', {'obj': propiedad})
