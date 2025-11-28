from django import forms
from django.utils import timezone
from datetime import timedelta, time
from .models import Turno
from mascotas.models import Mascota


class TurnoCreateForm(forms.ModelForm):
    class Meta:
        model = Turno
        fields = ['fecha', 'motivo', 'mascota']
        widgets = {
            'fecha': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'motivo': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Motivo de la consulta...'
            }),
        }
        labels = {
            'fecha': 'Fecha y hora del turno',
            'motivo': 'Motivo (opcional)',
            'mascota': 'Mascota',
        }

    def __init__(self, *args, user=None, **kwargs):
        """
        Filtrar solo las mascotas del usuario logueado.
        """
        super().__init__(*args, **kwargs)

        if user:
            self.fields['mascota'].queryset = Mascota.objects.filter(dueño=user)
        else:
            self.fields['mascota'].queryset = Mascota.objects.none()

        # Opcional: para que Bootstrap se aplique
        self.fields['mascota'].widget.attrs.update({'class': 'form-control'})

    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']

        hoy = timezone.localdate()
        mañana = hoy + timedelta(days=1)

        if fecha.date() < mañana:
            raise forms.ValidationError(
                "El turno debe solicitarse con 1 día de anticipación."
            )

        if fecha.minute not in (0, 30):
            raise forms.ValidationError(
                "El horario debe ser en punto o y media (ej: 10:00 o 10:30)."
            )

        hora_min = time(8, 0)
        hora_max = time(20, 0)

        if not (hora_min <= fecha.time() <= hora_max):
            raise forms.ValidationError(
                "El turno debe estar dentro del horario laboral (8:00 a 20:00)."
            )

        return fecha
