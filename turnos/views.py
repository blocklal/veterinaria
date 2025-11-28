from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import TurnoCreateForm
from .models import Turno

# Create your views here.

def crear_turno(request):
    if request.method == 'POST':
        form = TurnoCreateForm(request.POST, user=request.user)
        if form.is_valid():
            turno = form.save(commit=False)
            turno.cliente = request.user
            turno.save()
            #return redirect('dashboard')
    else:
        form = TurnoCreateForm(user=request.user)

    return render(request, 'crear_turno.html', {'form': form})

@login_required
def panel_veterinario(request):

    if not request.user.groups.filter(name="Veterinario").exists():
        return HttpResponseForbidden("No tenés permiso para acceder a este panel.")

    turnos_pendientes = Turno.objects.filter(estado="pendiente").order_by("fecha")

    return render(request, "panel_veterinario.html", {
        "turnos": turnos_pendientes
    })


@login_required
def aceptar_turno(request, turno_id):

    if not request.user.groups.filter(name="Veterinario").exists():
        return HttpResponseForbidden("No tenés permiso para aceptar turnos.")

    turno = get_object_or_404(Turno, id=turno_id)

    turno.estado = "aceptado"
    turno.veterinario = request.user
    turno.save()

    return redirect("panel_veterinario")

@login_required
def rechazar_turno(request, turno_id):

    if not request.user.groups.filter(name="Veterinario").exists():
        return HttpResponseForbidden("No tenés permiso para aceptar turnos.")

    turno = get_object_or_404(Turno, id=turno_id)

    turno.estado = "rechazado"
    turno.veterinario = request.user
    turno.save()

    return redirect("panel_veterinario")

@login_required
def mis_turnos(request):
    turnos = Turno.objects.all().order_by('fecha')

    return render(request, "mis_turnos.html", {"turnos": turnos})