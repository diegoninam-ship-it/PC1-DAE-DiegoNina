from django.shortcuts import render, redirect, get_object_or_404
from .models import Propietario
from .forms import PropietarioForm

def lista_propietarios(request):
    data = Propietario.objects.all()
    return render(request, 'propietarios/lista.html', {'propietarios': data})

def crear_propietario(request):
    form = PropietarioForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_propietarios')
    return render(request, 'propietarios/form.html', {'form': form})

def editar_propietario(request, id):
    propietario = get_object_or_404(Propietario, id=id)
    form = PropietarioForm(request.POST or None, instance=propietario)

    if form.is_valid():
        form.save()
        return redirect('lista_propietarios')

    return render(request, 'propietarios/form.html', {'form': form})

def eliminar_propietario(request, id):
    propietario = get_object_or_404(Propietario, id=id)

    if request.method == 'POST':
        propietario.delete()
        return redirect('lista_propietarios')

    return render(request, 'propietarios/confirmar_eliminar.html', {'obj': propietario})