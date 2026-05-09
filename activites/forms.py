from django import forms
from .models import Activite, Responsable, Materiel



class RechercheForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control', 'placeholder': 'Rechercher une activité...'
    }))
    responsable = forms.ModelChoiceField(
        queryset=Responsable.objects.all(), required=False,
        empty_label="Tous les responsables",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date_debut = forms.DateField(required=False, widget=forms.DateInput(attrs={
        'class': 'form-control', 'type': 'date'
    }))
    materiel = forms.ModelChoiceField(
        queryset=Materiel.objects.all(), required=False,
        empty_label="Tout le matériel",
        widget=forms.Select(attrs={'class': 'form-select'})
    )