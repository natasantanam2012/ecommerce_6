from django import forms
from .models import OrdenTrabajo

class OrdenForm(forms.ModelForm):
    class Meta:
        model = OrdenTrabajo
        fields = ['num_orden', 'paciente']
        widgets = {
            'num_orden': forms.TextInput(attrs={'class': 'form-control'}),
            'paciente': forms.TextInput(attrs={'class': 'form-control'}),
        }
