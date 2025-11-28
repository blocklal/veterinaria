from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import MascotaForm
from .models import Mascota

# Create your views here.

def registrar_mascota(request):
    if request.method == 'POST':
        form = MascotaForm(request.POST)
        if form.is_valid():
            mascota = form.save(commit=False)
            mascota.dueño = request.user
            mascota.save()
            #return redirect('lista_mascotas')
    else:
        form = MascotaForm()

    return render(request, 'registrar_mascota.html', {'form': form})

@login_required
def mis_mascotas(request):
    mascotas = Mascota.objects.filter(dueño=request.user)
    return render(request, "mis_mascotas.html", {"mascotas": mascotas})