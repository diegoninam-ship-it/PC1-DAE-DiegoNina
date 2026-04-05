from django.shortcuts import render, redirect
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
