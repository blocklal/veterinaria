from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import Group, User
from django.contrib.auth.decorators import login_required, user_passes_test
from mascotas.models import Mascota
from turnos.models import Turno

# Create your views here.

def es_veterinario(user):
    return user.groups.filter(name="Veterinario").exists()

@login_required
@user_passes_test(es_veterinario)
def duenos(request):
    duenos = User.objects.filter(mascotas__isnull=False).distinct()

    return render(request, 'lista_duenos.html', {
        'duenos': duenos
    })

def mascotas_del_dueno(request, dueno_id):
    dueno = get_object_or_404(User, id=dueno_id)
    mascotas = Mascota.objects.filter(dueño=dueno)

    return render(request, "mascotas_del_dueno.html", {
        "dueno": dueno,
        "mascotas": mascotas
    })

def turnos_de_mascota(request, mascota_id):
    mascota = get_object_or_404(Mascota, id=mascota_id)
    turnos = Turno.objects.filter(mascota=mascota).order_by('-fecha')

    return render(request, "turnos_de_mascota.html", {
        "mascota": mascota,
        "turnos": turnos
    })
